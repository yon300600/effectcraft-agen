#!/usr/bin/env python3
"""Build the narrow, verified source-animation -> EffectCraft action map.

Mappings are deliberately curated by exact source effect/parameter labels and target EffectCraft
match names/parameter ids. Everything else remains unmapped rather than receiving invented keys.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEMANTIC = ROOT / "Semantic"
OUTPUT = SEMANTIC / "mapped-animation-actions.json"
JS_BEGIN = "  // BEGIN GENERATED SOURCE ANIMATION DATA (Tests/generate_animation_actions.py)\n"
JS_END = "  // END GENERATED SOURCE ANIMATION DATA\n"
SCRIPT = ROOT / "Scripts" / "FFX Preset Pack.jsx"
# action id, source effect name, target scripting match name, source label, target parameter id
RULES = {
    "shakeTurbulent": [("Turbulent Displace", "ADBE Turbulent Displace", "Amount", "amount"),
                       ("Turbulent Displace", "ADBE Turbulent Displace", "Size", "size")],
    "shakeSkew": [("Transform", "ADBE Geometry2", "Skew", "skew")],
    **{f"text{i}": [("Gaussian Blur", "ADBE Gaussian Blur 2", "Blurriness", "blurriness")] for i in range(1, 6)},
}

def build():
    result = {"format": "effectcraft-source-animation-actions-v1", "actions": {}}
    for action, rules in RULES.items():
        preset = next((p for p in json.loads((ROOT / "manifest.json").read_text())["presets"] if p["action_id"] == action), None)
        if preset is None:
            raise ValueError(f"No manifest entry for {action}")
        data = json.loads((SEMANTIC / (Path(preset["source_file"]).stem + ".semantic.json")).read_text())
        tracks = []
        for source_effect, target_effect, source_param, target_param in rules:
            hits = []
            for effect in data["effect_stack"]:
                if effect["match_name"] != source_effect:
                    continue
                for param in effect["parameters"]:
                    if param["name"] == source_param and param["keyframe_count"]:
                        hits.append((effect, param))
            if len(hits) != 1:
                raise ValueError(f"{action}: expected one animated {source_effect}.{source_param}, found {len(hits)}")
            effect, param = hits[0]
            records = param["keyframes"]
            if not records or any(not isinstance(k["value"], (int, float)) for k in records):
                raise ValueError(f"{action}: {source_param} is not a nonempty scalar animation")
            tracks.append({
                "source_effect_order": effect["order"], "source_effect": source_effect,
                "source_parameter": source_param, "source_match_name": param["match_name"],
                "source_type": param["source_type_name"], "target_effect": target_effect,
                "target_parameter": target_param, "time_policy": "source absolute seconds (unchanged)",
                "keyframes": records,
            })
        result["actions"][action] = {"source_file": preset["source_file"], "tracks": tracks}
    return result

def main():
    data = build()
    OUTPUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # Include only executable data; source_type/raw record evidence remains in the JSON artifact.
    js = {action: [{"targetEffect": t["target_effect"], "targetParameter": t["target_parameter"],
                    "keyframes": t["keyframes"]} for t in value["tracks"]]
          for action, value in data["actions"].items()}
    block = JS_BEGIN + "  var SOURCE_ANIMATIONS = " + json.dumps(js, separators=(",", ":"), ensure_ascii=False) + ";\n" + JS_END
    text = SCRIPT.read_text(encoding="utf-8")
    if JS_BEGIN in text:
        start = text.index(JS_BEGIN); end = text.index(JS_END, start) + len(JS_END)
        text = text[:start] + block + text[end:]
    else:
        marker = "  function selectedLayer(requireText) {\n"
        if marker not in text: raise ValueError("JS insertion point not found")
        text = text.replace(marker, block + marker, 1)
    SCRIPT.write_text(text, encoding="utf-8")
    print(f"Generated {sum(len(v['tracks']) for v in data['actions'].values())} source-faithful animated property mappings across {len(data['actions'])} actions")

if __name__ == "__main__":
    main()
