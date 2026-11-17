#!/usr/bin/env python3
"""Loss-preserving structural reader for the supplied RIFX/FaFX FFX samples.

It decodes every source independently, validates its checksum/size/container, walks the
actual chunk boundaries, records all raw chunk payloads for unknown/proprietary fields, and
extracts effect order, parameter labels and opaque value/keyframe payloads. It intentionally
never claims to decode vendor-specific binary parameter semantics that are not established.
"""
from __future__ import annotations
import base64, hashlib, json, pathlib, struct, sys
from collections import Counter
from ffx_animation import DecodeError, decode_keyframes, decode_tdb4

ROOT = pathlib.Path(__file__).resolve().parents[1]
WRAPPER = ROOT / 'SourceData' / 'FFX_sources_lossless_JSON.json'
ORIGINALS = ROOT / 'SourceData' / 'Original_FFX'
OUT = ROOT / 'Semantic'

class ParseError(ValueError): pass

def u32(b, pos):
    if pos + 4 > len(b): raise ParseError(f'truncated u32 at {pos}')
    return struct.unpack_from('>I', b, pos)[0]

def read_chunks(data: bytes, start: int, end: int, depth=0):
    if depth > 80: raise ParseError('chunk nesting exceeds 80')
    chunks=[]; pos=start
    while pos < end:
        if pos + 8 > end:
            if any(data[pos:end]): raise ParseError(f'nonzero trailing bytes in chunk list at {pos}')
            break
        tag=data[pos:pos+4].decode('latin1'); size=u32(data,pos+4)
        payload=pos+8; stop=payload+size
        if stop > end: raise ParseError(f'{tag} at {pos} overruns parent ({stop}>{end})')
        node={'id':tag,'offset':pos,'size':size,'payload_offset':payload,
              'payload_hex':data[payload:stop].hex()}
        if tag == 'LIST':
            if size < 4: raise ParseError(f'LIST at {pos} shorter than form')
            node['form']=data[payload:payload+4].decode('latin1')
            node['children']=read_chunks(data,payload+4,stop,depth+1)
        chunks.append(node)
        pos=stop+(size&1)
    return chunks

def descendants(nodes):
    for n in nodes:
        yield n
        yield from descendants(n.get('children',[]))

def text_chunk(data,node):
    p=node['payload_offset']; raw=data[p:p+node['size']]
    # AE strings are commonly Utf8 followed by a big-endian byte length and text.
    if raw.startswith(b'Utf8') and len(raw)>=8:
        n=int.from_bytes(raw[4:8],'big')
        if n <= len(raw)-8:
            return raw[8:8+n].decode('utf-8','replace').rstrip('\0')
    return raw.rstrip(b'\0').decode('utf-8','replace')

def byid(nodes, ident): return [n for n in descendants(nodes) if n['id']==ident]
def named_value(data,nodes,ident):
    vals=byid(nodes,ident)
    return text_chunk(data,vals[0]) if vals else None

def effect_descriptors(data,effect_node):
    """Read only explicit parT/tdmn/pard descriptor pairs from each effect snapshot."""
    result={}
    for node in descendants(effect_node.get('children',[])):
        if node['id']!='LIST' or node.get('form')!='parT': continue
        pending=None; last=None
        for child in node.get('children',[]):
            if child['id']=='tdmn':
                pending=text_chunk(data,child); last=None
            elif child['id']=='pard' and pending:
                raw=data[child['payload_offset']:child['payload_offset']+child['size']]
                if len(raw)!=148: continue
                kind=struct.unpack_from('>I',raw,12)[0]
                flags=struct.unpack_from('>I',raw,4)[0]
                label=raw[16:80].split(b'\0',1)[0].decode('utf-8','replace')
                result[pending]={'descriptor_kind':kind,'descriptor_flags':flags,
                                 'descriptor_name':label or pending,'descriptor_payload_hex':raw.hex()}
                last=pending; pending=None
            elif child['id']=='pdnm' and last:
                result[last]['dropdown_choices']=text_chunk(data,child).split('|')
    return result

def decode_current_value(raw,kind,dims):
    names={1:'Number',2:'Number',3:'Angle',4:'Boolean',5:'Color',6:'Point',7:'Popup',9:'Number',10:'Number'}
    if kind not in names or dims<1 or dims>4 or len(raw)<dims*8: return None,names.get(kind,'Unknown')
    vals=list(struct.unpack_from('>'+('d'*dims),raw))
    if not all(__import__('math').isfinite(v) for v in vals): return None,names[kind]
    if kind==4 and dims==1 and vals[0] in (0,1): return bool(vals[0]),names[kind]
    if kind==7 and dims==1 and vals[0].is_integer(): return int(vals[0]),names[kind]
    if kind in (5,6) or dims>1: return vals,names[kind]
    return vals[0],names[kind]

def parse_item(meta):
    path=ORIGINALS/meta['filename']; b=path.read_bytes()
    wrapped=base64.b64decode(meta['source_ffx_base64'],validate=True)
    if wrapped != b: raise ParseError(f'{meta["filename"]}: extracted source differs from authoritative Base64')
    actual_hash=hashlib.sha256(b).hexdigest()
    if len(b)!=meta['size_bytes']: raise ParseError(f'{meta["filename"]}: size mismatch {len(b)} != {meta["size_bytes"]}')
    if actual_hash!=meta['sha256']: raise ParseError(f'{meta["filename"]}: SHA-256 mismatch')
    if b[:4]!=b'RIFX' or b[8:12]!=b'FaFX': raise ParseError(f'{meta["filename"]}: not RIFX/FaFX')
    declared=u32(b,4)
    container_end=declared+8
    if container_end>len(b) or container_end<12: raise ParseError('invalid RIFX declared length')
    tree=read_chunks(b,12,container_end)
    flat=list(descendants(tree)); chunk_counts=Counter(n['id'] for n in flat)
    # tdmn effect IDs and visible display strings are sibling records in FaFX, not necessarily
    # children of the associated tdbs value record. Capture those relationships by order.
    param_ids={}; effect_displays={}
    for parent in flat:
        siblings=parent.get('children',[])
        for i,child in enumerate(siblings):
            if child['id']=='LIST' and child.get('form')=='tdbs' and i>0 and siblings[i-1]['id']=='tdmn':
                param_ids[child['offset']]=text_chunk(b,siblings[i-1])
            if child['id']=='LIST' and child.get('form')=='sspc' and i>0 and siblings[i-1]['id']=='tdsn':
                effect_displays[child['offset']]=text_chunk(b,siblings[i-1])
    effects=[]
    for n in flat:
        if n['id']!='LIST' or n.get('form')!='sspc': continue
        fn=next((c for c in n.get('children',[]) if c['id']=='fnam'),None)
        if not fn: continue
        effect_name=text_chunk(b,fn)
        descriptors=effect_descriptors(b,n)
        params=[]
        for t in descendants(n.get('children',[])):
            if t['id']!='LIST' or t.get('form')!='tdbs': continue
            pname=named_value(b,t.get('children',[]),'tdsn')
            if not pname: continue
            kids=list(descendants(t.get('children',[])))
            match_id=param_ids.get(t['offset'])
            descriptor=descriptors.get(match_id,{})
            kind=descriptor.get('descriptor_kind')
            tdb4=next((x for x in kids if x['id']=='tdb4'),None)
            cdat=next((x for x in kids if x['id']=='cdat'),None)
            stream_meta={}; static_value=None; type_name='Unknown'; metadata_error=None
            if tdb4:
                raw4=b[tdb4['payload_offset']:tdb4['payload_offset']+tdb4['size']]
                try:
                    stream_meta=decode_tdb4(raw4)
                    if cdat and kind is not None:
                        rawc=b[cdat['payload_offset']:cdat['payload_offset']+cdat['size']]
                        static_value,type_name=decode_current_value(rawc,kind,stream_meta['dimensions'])
                except DecodeError as e: metadata_error=str(e)
            keyframe_streams=[]; keyframe_warnings=[]
            for container in kids:
                if container['id']!='LIST' or container.get('form')!='list': continue
                leaves=container.get('children',[])
                hh=next((x for x in leaves if x['id']=='lhd3'),None)
                dd=next((x for x in leaves if x['id']=='ldat'),None)
                if not hh or not dd: continue
                hraw=b[hh['payload_offset']:hh['payload_offset']+hh['size']]
                draw=b[dd['payload_offset']:dd['payload_offset']+dd['size']]
                try:
                    if not stream_meta: raise DecodeError(metadata_error or 'No verified tdb4 metadata.')
                    decoded=decode_keyframes(hraw,draw,dimensions=stream_meta['dimensions'],
                      stream_flags=stream_meta['stream_flags'],time_base=stream_meta['time_base'],
                      value_kind=type_name)
                    keyframe_streams.append({'count':len(decoded),'keyframes':decoded,
                      'lhd3_hex':hraw.hex(),'ldat_hex':draw.hex(),'ldat_bytes':len(draw),'status':'DECODED'})
                except DecodeError as e:
                    keyframe_warnings.append(str(e))
                    keyframe_streams.append({'count':0,'keyframes':[],'lhd3_hex':hraw.hex(),
                      'ldat_hex':draw.hex(),'ldat_bytes':len(draw),'status':'OPAQUE_UNSUPPORTED','reason':str(e)})
            params.append({'name':pname,'match_name':match_id,
                **descriptor,'source_type':kind,'source_type_name':type_name,
                'static_value':static_value,'stream_metadata':stream_meta,
                'metadata_decode_warning':metadata_error,
                'current_value_payload_hex': (b[cdat['payload_offset']:cdat['payload_offset']+cdat['size']].hex() if cdat else None),
                'keyframe_streams':keyframe_streams,
                'keyframes':[k for s in keyframe_streams for k in s['keyframes']],
                'keyframe_count':sum(s['count'] for s in keyframe_streams),
                'keyframe_warnings':keyframe_warnings,
                'keyframe_payload_bytes':sum(s['ldat_bytes'] for s in keyframe_streams),
                'interpretation':'typed only for verified descriptors/layouts; raw descriptor, tdb4, lhd3 and ldat are retained'})
        # Exclude host-global selector / parade records; the effect block's fnam identifies this instance.
        effects.append({'order':len(effects)+1,'match_name':effect_name,
                        'display_name':effect_displays.get(n['offset'],effect_name),'parameters':params,
                        'parameter_record_count':len(params)})
    # Retain full chunk tree, including any unknown chunks and byte payloads.
    decoded_keyframe_count=sum(p['keyframe_count'] for e in effects for p in e['parameters'])
    opaque_stream_count=sum(1 for e in effects for p in e['parameters'] for s in p['keyframe_streams'] if s['status']!='DECODED')
    keyframes=[{'header_hex':b[n['payload_offset']:n['payload_offset']+n['size']].hex(),
                'bytes':n['size'],'offset':n['offset']} for n in flat if n['id']=='lhd3']
    data_chunks=[{'payload_hex':b[n['payload_offset']:n['payload_offset']+n['size']].hex(),
                  'bytes':n['size'],'offset':n['offset']} for n in flat if n['id']=='ldat']
    return {'source':{'filename':meta['filename'],'archive_path':meta['archive_path'],
                      'size_bytes':len(b),'sha256':actual_hash,'declared_rifx_size':declared,
                      'trailing_bytes_outside_declared_container':len(b)-container_end,
                      'integrity':'PASS'},
            'container':{'magic':'RIFX','form':'FaFX','endianness':'big-endian chunk lengths',
                         'parsed_container_bytes':container_end,'chunk_count':len(flat),
                         'chunk_counts':dict(sorted(chunk_counts.items()))},
            'effect_stack':effects,'keyframe_streams':{'lhd3_headers':keyframes,
                         'ldat_payloads':data_chunks,'stream_count':len(data_chunks),
                         'decoded_keyframes':decoded_keyframe_count,'opaque_stream_count':opaque_stream_count,
                         'note':'Verified scalar/vector/color profiles are decoded from lhd3/ldat using the per-property tdb4 time base; all bytes remain preserved. Unsupported profiles are explicitly opaque.'},
            'unknown_data_policy':'All chunk payload bytes, including unknown/proprietary chunks, are retained in chunk_tree; original binary is separately preserved unchanged.',
            'chunk_tree':tree}

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    wrapper=json.loads(WRAPPER.read_text(encoding='utf-8'))
    if wrapper.get('format')!='ffx-lossless-json-wrapper-v1' or wrapper.get('file_count')!=15:
        raise ParseError('unexpected wrapper format or preset count')
    results=[]
    for m in wrapper['items']:
        result=parse_item(m); results.append(result)
        (OUT/(pathlib.Path(m['filename']).stem+'.semantic.json')).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        eff=', '.join(e['match_name'] for e in result['effect_stack']) or '(no effect records parsed)'
        report=(f"# {m['filename']} — RIFX/FaFX parse report\n\n"
          f"- SHA-256 / size: PASS ({result['source']['sha256']}, {result['source']['size_bytes']} bytes)\n"
          f"- Container: {result['container']['magic']}/{result['container']['form']}; {result['container']['chunk_count']} chunks\n"
          f"- Effect instances in stored order: {len(result['effect_stack'])}\n- Stack: {eff}\n"
          f"- lhd3 headers: {len(result['keyframe_streams']['lhd3_headers'])}; ldat streams: {result['keyframe_streams']['stream_count']}\n"
          f"- Decoded keyframes: {result['keyframe_streams']['decoded_keyframes']}; opaque unsupported streams: {result['keyframe_streams']['opaque_stream_count']}\n"
          f"- Values/unknown chunks: preserved as hex in semantic JSON, not silently discarded.\n")
        (OUT/(pathlib.Path(m['filename']).stem+'.report.md')).write_text(report,encoding='utf-8')
    # Deterministic overall inventory, canonical names independently derived from the supplied 15 files.
    (OUT/'parse-summary.json').write_text(json.dumps({'format':'effectcraft-ffx-parse-summary-v1','preset_count':len(results),
       'integrity_pass_count':sum(r['source']['integrity']=='PASS' for r in results),
       'results':[{'filename':r['source']['filename'],'sha256':r['source']['sha256'],
                   'effect_stack':[e['match_name'] for e in r['effect_stack']],
                   'effect_count':len(r['effect_stack']),'ldat_stream_count':r['keyframe_streams']['stream_count'],
                   'decoded_keyframe_count':r['keyframe_streams']['decoded_keyframes'],'opaque_stream_count':r['keyframe_streams']['opaque_stream_count'],'parsing':'typed where verified; raw data preserved'} for r in results]},indent=2)+'\n')
    print(f'Parsed {len(results)} files; integrity PASS {sum(r["source"]["integrity"]=="PASS" for r in results)}/15')
    for r in results: print(f"{r['source']['filename']}: {len(r['effect_stack'])} effects, {r['keyframe_streams']['stream_count']} ldat streams")
if __name__=='__main__':
    try: main()
    except Exception as e: print(f'ERROR: {e}',file=sys.stderr); raise
