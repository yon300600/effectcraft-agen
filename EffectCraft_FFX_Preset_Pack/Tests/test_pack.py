#!/usr/bin/env python3
"""Offline acceptance checks; no claim of EffectCraft runtime/render verification."""
import base64, hashlib, importlib.util, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
TESTS=ROOT/'Tests'
wrapper=json.loads((ROOT/'SourceData'/'FFX_sources_lossless_JSON.json').read_text())
manifest=json.loads((ROOT/'manifest.json').read_text())
summary=json.loads((ROOT/'Semantic'/'parse-summary.json').read_text())
actions=json.loads((ROOT/'Semantic'/'mapped-animation-actions.json').read_text())
assert wrapper['file_count']==15 and len(wrapper['items'])==15
assert len(manifest['presets'])==15 and len({p['id'] for p in manifest['presets']})==15
assert summary['integrity_pass_count']==15 and summary['preset_count']==15
for src in wrapper['items']:
    binary=(ROOT/'SourceData'/'Original_FFX'/src['filename']).read_bytes()
    assert len(binary)==src['size_bytes'],src['filename']
    assert hashlib.sha256(binary).hexdigest()==src['sha256'],src['filename']
    assert base64.b64decode(src['source_ffx_base64'],validate=True)==binary,src['filename']
    stem=pathlib.Path(src['filename']).stem
    sem=json.loads((ROOT/'Semantic'/f'{stem}.semantic.json').read_text())
    assert sem['source']['integrity']=='PASS'
    assert (ROOT/'Semantic'/f'{stem}.report.md').exists()
    assert sum(p['keyframe_count'] for e in sem['effect_stack'] for p in e['parameters']) == sem['keyframe_streams']['decoded_keyframes']
assert sum(r['decoded_keyframe_count'] for r in summary['results']) == 70
assert sum(r['ldat_stream_count'] for r in summary['results']) == 26
assert sum(r['opaque_stream_count'] for r in summary['results']) == 0
assert actions['format']=='effectcraft-source-animation-actions-v1'
# Regenerate mapping in memory and prove each generated target track is a literal copy of its
# source decoded keyframes, including source timestamps, values, interpolation and ease metadata.
spec=importlib.util.spec_from_file_location('generate_animation_actions',TESTS/'generate_animation_actions.py')
module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
assert actions == module.build()
for action, record in actions['actions'].items():
    preset=next(p for p in manifest['presets'] if p['action_id']==action)
    sem=json.loads((ROOT/'Semantic'/(pathlib.Path(preset['source_file']).stem+'.semantic.json')).read_text())
    for track in record['tracks']:
        effect=sem['effect_stack'][track['source_effect_order']-1]
        source=next(p for p in effect['parameters'] if p['match_name']==track['source_match_name'])
        assert source['keyframes']==track['keyframes']
script=(ROOT/'Scripts'/'FFX Preset Pack.jsx').read_text()
for p in manifest['presets']:
    assert p['original_name'] in script,p['original_name']
    assert f'"{p["action_id"]}"' in script,p['action_id']
pairs=set(re.findall(r'\["([^"\n]+)",\s*"([A-Za-z0-9]+)"\]',script))
assert {(p['original_name'],p['action_id']) for p in manifest['presets']} <= pairs
embedded=re.search(r'var SOURCE_ANIMATIONS = (\{.*\});',script)
assert embedded, 'generated source animations must be embedded in the installable panel'
script_actions=json.loads(embedded.group(1))
expected={action:[{'targetEffect':t['target_effect'],'targetParameter':t['target_parameter'],'keyframes':t['keyframes']} for t in value['tracks']] for action,value in actions['actions'].items()}
assert script_actions==expected, 'installable panel data must match the tested mapping artifact'
assert 'prop.setValueAtTime(keys[i].time_seconds, keys[i].value)' in script
assert 'prop.setTemporalEaseAtKey(index' in script
assert 'setThreePoint(p,ts,values)' not in script, 'shake actions must not fabricate generic animation'
# The parser's raw keyframe and unknown source bytes remain available in each semantic JSON.
for src in wrapper['items']:
    sem=json.loads((ROOT/'Semantic'/(pathlib.Path(src['filename']).stem+'.semantic.json')).read_text())
    assert sem['unknown_data_policy'].startswith('All chunk payload bytes')
print('PASS: source bytes, checksums and sizes verified for 15/15')
print('PASS: 70 source keyframes decoded across 26 streams; no opaque streams in this pack')
print(f"PASS: {sum(len(v['tracks']) for v in actions['actions'].values())} mapped animated target properties exactly match decoded source keyframes")
print('PASS: unmapped third-party/proprietary animation remains explicitly outside generated actions')
print('UNVERIFIED: EffectCraft application load/apply/render/save/reopen (runtime unavailable in this environment)')
