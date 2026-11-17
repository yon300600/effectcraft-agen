"""Conservative typed decoder for observed FaFX tdb4/lhd3/ldat profiles.

The decoder returns no guessed data: a record is either validated as one of the
supported layouts or retained opaque by the caller. Times use each property's
stored tdb4 time base (not a global constant).
"""
from __future__ import annotations
import math, struct

INTERPOLATION={1:'Linear',2:'Bezier',3:'Hold'}
TYPE_NAMES={1:'OneD',2:'OneD',3:'Angle',4:'Boolean',5:'Color',6:'TwoD',7:'Popup',9:'OneD',10:'OneD'}
class DecodeError(ValueError): pass

def decode_tdb4(raw: bytes) -> dict:
    if len(raw)!=124 or raw[:2]!=b'\xdb\x99':
        raise DecodeError('Unrecognized tdb4 descriptor (expected DB99, 124 bytes).')
    dims,flags=struct.unpack_from('>HH',raw,2)
    base=struct.unpack_from('>I',raw,12)[0]
    if not 1<=dims<=8: raise DecodeError(f'Unsupported property dimensions: {dims}')
    if base==0: raise DecodeError('No valid per-property time base in tdb4.')
    return {'dimensions':dims,'stream_flags':flags,'time_base':base,
            'spatial':bool(flags&8),'animated':bool(raw[68]),
            'expression_bytes':raw[120:124].hex() if any(raw[120:124]) else None,
            'tdb4_hex':raw.hex()}

def decode_keyframes(header: bytes,data: bytes,*,dimensions:int,stream_flags:int,time_base:int,value_kind:str='unknown') -> list[dict]:
    if len(header)!=52 or struct.unpack_from('>I',header)[0]!=0x00D00BEE:
        raise DecodeError('Unknown lhd3 header; expected D00BEE magic and 52 bytes.')
    _,_,count,field3,record_size,item_type=struct.unpack_from('>6I',header)
    if not 1<=dimensions<=8 or time_base<=0 or item_type!=4 or count<1:
        raise DecodeError('Unsupported lhd3 metadata (dimension/timebase/type/count).')
    if stream_flags&2:
        if value_kind=='color' and dimensions==4 and stream_flags in (6,7):
            return _decode_color(header,data,count,record_size,time_base)
        raise DecodeError('Spatial/color/single-ease layout is not supported for this source type.')
    if stream_flags & ~1:
        raise DecodeError(f'Unrecognized tdb4 stream flags 0x{stream_flags:x}.')
    normal_size=8+40*dimensions
    interleaved=False
    if len(data)==count*record_size and record_size==normal_size:
        pass
    elif dimensions>1 and field3==dimensions and record_size==48 and len(data)==count*dimensions*record_size:
        interleaved=True
    else:
        raise DecodeError(f'ldat length/layout mismatch: count={count}, record={record_size}, dims={dimensions}, bytes={len(data)}.')
    keys=[]
    for i in range(count):
        offset=i*record_size*(dimensions if interleaved else 1)
        dims_values=[[],[],[],[],[]]
        in_types=[]; out_types=[]; flags_by_dim=[]
        ticks=None
        for dim in range(dimensions):
            o=offset+dim*48 if interleaved else offset
            tick=struct.unpack_from('>i',data,o)[0]
            if tick==-(2**31): raise DecodeError('Sentinel keyframe time is unsupported.')
            if ticks is None: ticks=tick
            elif tick!=ticks: raise DecodeError('Interleaved component times differ; refusing to combine dimensions.')
            incoming,outgoing=data[o+4],data[o+5]
            flags=struct.unpack_from('>H',data,o+6)[0]
            if incoming not in INTERPOLATION or outgoing not in INTERPOLATION or flags&~0x7C8:
                raise DecodeError('Unknown interpolation code or keyframe flag.')
            values=(struct.unpack_from('>5d',data,o+8) if interleaved else
                    tuple(struct.unpack_from('>d',data,o+8+(field*dimensions+dim)*8)[0] for field in range(5)))
            if not all(math.isfinite(x) for x in values): raise DecodeError('Non-finite keyframe value/tangent.')
            value,in_speed,influence_out,out_speed,influence_in=values
            # In this layout, the second and fourth doubles are tangent velocities;
            # the third and fifth are the corresponding normalized influences.
            # names below reflect AE's incoming/outgoing handles.
            if not 0.0<=influence_out<=1.0 or not 0.0<=influence_in<=1.0:
                raise DecodeError('Temporal influence outside normalized 0..1 range.')
            dims_values[0].append(value)
            dims_values[1].append(in_speed); dims_values[2].append(influence_out)
            dims_values[3].append(out_speed); dims_values[4].append(influence_in)
            in_types.append(INTERPOLATION[incoming]); out_types.append(INTERPOLATION[outgoing]); flags_by_dim.append(flags)
        if any(a!=b for a,b in zip(flags_by_dim,flags_by_dim[1:])):
            raise DecodeError('Multidimensional keyframe components have inconsistent flags.')
        kvalue=dims_values[0][0] if dimensions==1 else dims_values[0]
        if value_kind=='Boolean':
            if dimensions!=1 or kvalue not in (0,1): raise DecodeError('Boolean key value is not 0 or 1.')
            kvalue=bool(kvalue)
        if value_kind=='Popup':
            if dimensions!=1 or not float(kvalue).is_integer(): raise DecodeError('Popup key value is not integer.')
            kvalue=int(kvalue)
        keys.append({'ticks':ticks,'time_base':time_base,'time_seconds':ticks/time_base,'value':kvalue,
          'in_interpolation':in_types,'out_interpolation':out_types,
          'in_speed':dims_values[1][0] if dimensions==1 else dims_values[1],
          'in_influence':dims_values[2][0] if dimensions==1 else dims_values[2],
          'out_speed':dims_values[3][0] if dimensions==1 else dims_values[3],
          'out_influence':dims_values[4][0] if dimensions==1 else dims_values[4],
          'source_flags':flags_by_dim[0], 'temporal_continuous':bool(flags_by_dim[0]&8),
          'source_spatial_code':bool(flags_by_dim[0]&0x40)})
    if any(a['ticks']>=b['ticks'] for a,b in zip(keys,keys[1:])):
        raise DecodeError('Keyframe times are not strictly increasing.')
    return keys

def _decode_color(header:bytes,data:bytes,count:int,record_size:int,time_base:int)->list[dict]:
    if record_size!=152 or len(data)!=count*record_size:
        raise DecodeError('Color ldat does not match 152-byte records.')
    out=[]
    for i in range(count):
        o=i*record_size
        ticks,kin,kout,flags,spatial,reserved=struct.unpack_from('>iBBHII',data,o)
        if ticks==-(2**31) or kin not in (1,3) or kout not in (1,3) or flags&7!=1 or flags&~0x7C1 or spatial not in (0,2) or reserved!=0:
            raise DecodeError('Color keyframe interpolation/flags unsupported.')
        ease=struct.unpack_from('>5d',data,o+16)
        values=struct.unpack_from('>12d',data,o+56)
        if not all(math.isfinite(x) for x in (*ease,*values)) or not 0<=ease[2]<=1 or not 0<=ease[4]<=1 or any(x!=0 for x in values[4:]):
            raise DecodeError('Invalid color ease or non-zero unused color tangents.')
        out.append({'ticks':ticks,'time_base':time_base,'time_seconds':ticks/time_base,'value':list(values[:4]),
          'in_interpolation':[INTERPOLATION[kin]]*4,'out_interpolation':[INTERPOLATION[kout]]*4,
          'in_speed':None,'in_influence':None,'out_speed':None,'out_influence':None,
          'stored_single_ease':list(ease),'source_flags':flags,'temporal_continuous':False,
          'source_spatial_code':spatial})
    if any(a['ticks']>=b['ticks'] for a,b in zip(out,out[1:])): raise DecodeError('Color keyframe times are not increasing.')
    return out
