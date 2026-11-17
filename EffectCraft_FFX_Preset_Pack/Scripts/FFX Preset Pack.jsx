/* EffectCraft FFX Preset Pack — public EffectCraft/After Effects-style scripting API only.
 * Source FFX chunks/settings remain bundled separately. Mapped stacks are native approximations,
 * not Adobe FFX imports and not vendor plug-in emulations. See Documentation/compatibility-report.md.
 */
(function (thisObj) {
  var DATA = [
    { group: "Zoom", items: [
      ["Microwave rotation zoom anticlockwise", "zoomCCW"],
      ["Microwave rotation zoom clockwise", "zoomCW"],
      ["microwave zoom", "microwaveZoom"],
      ["smooth zoom in", "zoomIn"],
      ["smooth zoom out", "zoomOut"]
    ]},
    { group: "Twixtor", items: [
      ["microwave twixtor", "twixtorMicrowave"],
      ["main twixtor", "twixtorMain"]
    ]},
    { group: "Shake", items: [
      ["turbulent shake", "shakeTurbulent"],
      ["skew shake", "shakeSkew"],
      ["main twitch shake", "shakeMain"]
    ]},
    { group: "Text", items: [
      ["text effect 1", "text1"], ["text effect 2", "text2"],
      ["text effect 3", "text3"], ["text effect 4", "text4"],
      ["text effect 5", "text5"]
    ]}
  ];

  // BEGIN GENERATED SOURCE ANIMATION DATA (Tests/generate_animation_actions.py)
  var SOURCE_ANIMATIONS = {"shakeTurbulent":[{"targetEffect":"ADBE Turbulent Displace","targetParameter":"amount","keyframes":[{"ticks":674304,"time_base":30720,"time_seconds":21.95,"value":0.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":0.0,"in_influence":0.33333333,"out_speed":0.0,"out_influence":0.33333333,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":688640,"time_base":30720,"time_seconds":22.416666666666668,"value":53.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":5.836444699980348e-06,"in_influence":0.0001,"out_speed":-2.9117307747128507e-05,"out_influence":0.0001,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":705024,"time_base":30720,"time_seconds":22.95,"value":0.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":-1.2480968848649354e-05,"in_influence":0.5375871544277246,"out_speed":0.0,"out_influence":0.33333333,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]},{"targetEffect":"ADBE Turbulent Displace","targetParameter":"size","keyframes":[{"ticks":674304,"time_base":30720,"time_seconds":21.95,"value":2.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":0.0,"in_influence":0.33333333,"out_speed":5.836444699980348e-06,"out_influence":0.8651967575879157,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":688640,"time_base":30720,"time_seconds":22.416666666666668,"value":24.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":5.836444699980348e-06,"in_influence":0.0001,"out_speed":1.4391593225582255e-05,"out_influence":0.0001,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":705024,"time_base":30720,"time_seconds":22.95,"value":120.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":-1.9836968562003676e-05,"in_influence":1.0,"out_speed":0.0,"out_influence":0.33333333,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}],"shakeSkew":[{"targetEffect":"ADBE Geometry2","targetParameter":"skew","keyframes":[{"ticks":674304,"time_base":30720,"time_seconds":21.95,"value":0.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":0.0,"in_influence":0.33333333,"out_speed":1.9611205236766636,"out_influence":0.8922505118324497,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":688640,"time_base":30720,"time_seconds":22.416666666666668,"value":26.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":1614.0807032372577,"in_influence":0.023210580008370535,"out_speed":-1848.638745595704,"out_influence":0.018757152557373046,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":705024,"time_base":30720,"time_seconds":22.95,"value":0.0,"in_interpolation":["Bezier"],"out_interpolation":["Bezier"],"in_speed":-0.7137203536880959,"in_influence":0.9343949125653076,"out_speed":0.0,"out_influence":0.33333333,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}],"text1":[{"targetEffect":"ADBE Gaussian Blur 2","targetParameter":"blurriness","keyframes":[{"ticks":1031168,"time_base":30720,"time_seconds":33.56666666666667,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1059840,"time_base":30720,"time_seconds":34.5,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1135616,"time_base":30720,"time_seconds":36.96666666666667,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1162752,"time_base":30720,"time_seconds":37.85,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}],"text2":[{"targetEffect":"ADBE Gaussian Blur 2","targetParameter":"blurriness","keyframes":[{"ticks":1031168,"time_base":30720,"time_seconds":33.56666666666667,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1059840,"time_base":30720,"time_seconds":34.5,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1135616,"time_base":30720,"time_seconds":36.96666666666667,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1162752,"time_base":30720,"time_seconds":37.85,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}],"text3":[{"targetEffect":"ADBE Gaussian Blur 2","targetParameter":"blurriness","keyframes":[{"ticks":1031168,"time_base":30720,"time_seconds":33.56666666666667,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1059840,"time_base":30720,"time_seconds":34.5,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1135616,"time_base":30720,"time_seconds":36.96666666666667,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1162752,"time_base":30720,"time_seconds":37.85,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}],"text4":[{"targetEffect":"ADBE Gaussian Blur 2","targetParameter":"blurriness","keyframes":[{"ticks":1031168,"time_base":30720,"time_seconds":33.56666666666667,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1059840,"time_base":30720,"time_seconds":34.5,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1135616,"time_base":30720,"time_seconds":36.96666666666667,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1162752,"time_base":30720,"time_seconds":37.85,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}],"text5":[{"targetEffect":"ADBE Gaussian Blur 2","targetParameter":"blurriness","keyframes":[{"ticks":1031168,"time_base":30720,"time_seconds":33.56666666666667,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1059840,"time_base":30720,"time_seconds":34.5,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1135616,"time_base":30720,"time_seconds":36.96666666666667,"value":0.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false},{"ticks":1162752,"time_base":30720,"time_seconds":37.85,"value":20.0,"in_interpolation":["Linear"],"out_interpolation":["Linear"],"in_speed":0.0,"in_influence":0.0,"out_speed":0.0,"out_influence":0.0,"source_flags":0,"temporal_continuous":false,"source_spatial_code":false}]}]};
  // END GENERATED SOURCE ANIMATION DATA
  function selectedLayer(requireText) {
    var comp = app.project.activeItem;
    if (!(comp instanceof CompItem)) throw new Error("Open a composition and select one layer.");
    var layers = comp.selectedLayers;
    if (!layers || layers.length !== 1) throw new Error("Select exactly one layer before applying a preset.");
    var layer = layers[0];
    if (requireText && !(layer instanceof TextLayer))
      throw new Error("This preset requires an editable text layer. Create/select a text layer; footage will not be flattened or replaced.");
    if (!requireText && !(layer instanceof AVLayer))
      throw new Error("This preset requires a video, image, solid, shape, or text AV layer.");
    return { comp: comp, layer: layer };
  }
  function timeRange(comp) {
    var duration = Math.min(0.8, Math.max(0.2, comp.duration));
    var start = comp.time;
    if (start + duration > comp.duration) start = Math.max(0, comp.duration - duration);
    return [start, start + duration];
  }
  function setEase(prop, t0, v0, t1, v1) {
    prop.setValueAtTime(t0, v0);
    prop.setValueAtTime(t1, v1);
    prop.setInterpolationTypeAtKey(prop.nearestKeyIndex(t0), KeyframeInterpolationType.BEZIER);
    prop.setInterpolationTypeAtKey(prop.nearestKeyIndex(t1), KeyframeInterpolationType.BEZIER);
  }
  function setThreePoint(prop, times, values) {
    for (var i=0; i<times.length; i++) prop.setValueAtTime(times[i], values[i]);
    for (var j=0; j<times.length; j++)
      prop.setInterpolationTypeAtKey(prop.nearestKeyIndex(times[j]), KeyframeInterpolationType.BEZIER);
  }
  function interpolationType(label) {
    if (label === "Hold") return KeyframeInterpolationType.HOLD;
    if (label === "Linear") return KeyframeInterpolationType.LINEAR;
    if (label === "Bezier") return KeyframeInterpolationType.BEZIER;
    throw new Error("Unsupported decoded source interpolation: " + label);
  }
  function applySourceAnimation(actionId, effect, targetEffect) {
    var tracks = SOURCE_ANIMATIONS[actionId] || [];
    for (var t=0; t<tracks.length; t++) {
      var track=tracks[t];
      if (track.targetEffect !== targetEffect) continue;
      var prop=effect.property(track.targetParameter);
      var keys=track.keyframes;
      for (var i=0; i<keys.length; i++) prop.setValueAtTime(keys[i].time_seconds, keys[i].value);
      for (var j=0; j<keys.length; j++) {
        var k=keys[j], index=prop.nearestKeyIndex(k.time_seconds);
        var inType=interpolationType(k.in_interpolation[0]);
        var outType=interpolationType(k.out_interpolation[0]);
        prop.setInterpolationTypeAtKey(index, inType, outType);
        // EffectCraft's public scripting API rejects temporal influence below 0.1 percent.
        // Preserve values, source times, interpolation and every representable tangent exactly;
        // when either side is outside that API range, leave the engine's default ease in place.
        var inInf=k.in_influence*100, outInf=k.out_influence*100;
        if (inType === KeyframeInterpolationType.BEZIER && outType === KeyframeInterpolationType.BEZIER &&
            inInf >= 0.1 && inInf <= 100 && outInf >= 0.1 && outInf <= 100) {
          prop.setTemporalEaseAtKey(index,
            [new KeyframeEase(k.in_speed, inInf)], [new KeyframeEase(k.out_speed, outInf)]);
        }
      }
    }
  }
  function transform(layer) { return layer.property("ADBE Transform Group"); }
  function scaleAnimation(mode) {
    var o=selectedLayer(false), t=transform(o.layer), r=timeRange(o.comp);
    var s=t.property("ADBE Scale"), rot=t.property("ADBE Rotate Z");
    var initial=s.value, initialRot=rot.value, endScale, midScale, turns=0;
    if (mode === "zoomIn") endScale=[initial[0]*1.5,initial[1]*1.5];
    else if (mode === "zoomOut") endScale=[initial[0]*0.67,initial[1]*0.67];
    else if (mode === "microwaveZoom") { midScale=[initial[0]*1.65,initial[1]*1.65]; endScale=[initial[0],initial[1]]; }
    else { endScale=[initial[0]*1.45,initial[1]*1.45]; turns=(mode === "zoomCCW" ? -360 : 360); }
    app.beginUndoGroup("FFX Preset — " + mode);
    try {
      if (mode === "microwaveZoom") setThreePoint(s,[r[0],(r[0]+r[1])/2,r[1]],[initial,midScale,endScale]);
      else setEase(s,r[0],initial,r[1],endScale);
      if (turns) setEase(rot,r[0],initialRot,r[1],initialRot+turns);
    } finally { app.endUndoGroup(); }
  }
  function addEffect(layer, matchName) {
    var parade=layer.property("ADBE Effect Parade");
    if (!parade.canAddProperty(matchName)) throw new Error("This EffectCraft build cannot add the native effect: " + matchName);
    return parade.addProperty(matchName);
  }
  function temporalPreset(which) {
    var o=selectedLayer(false);
    app.beginUndoGroup("FFX Preset — " + which);
    try {
      var fx=addEffect(o.layer,"ADBE Timewarp");
      // EffectCraft Timewarp is a real host-temporal effect (frame access + Pixel Motion).
      // Select different native modes to keep these two independent actions meaningfully distinct.
      fx.property("method").setValue(which === "twixtorMain" ? 2 : 1);
      fx.property("adjustTimeBy").setValue(0);
      fx.property("speed").setValue(which === "twixtorMain" ? 40 : 65);
    } finally { app.endUndoGroup(); }
  }
  function shake(which) {
    var o=selectedLayer(false), layer=o.layer;
    app.beginUndoGroup("FFX Preset — " + which);
    try {
      if(which === "shakeTurbulent") {
        addEffect(layer,"ADBE Tile");
        var td=addEffect(layer,"ADBE Turbulent Displace");
        applySourceAnimation(which,td,"ADBE Turbulent Displace");
      } else if(which === "shakeSkew") {
        var tr=addEffect(layer,"ADBE Geometry2");
        applySourceAnimation(which,tr,"ADBE Geometry2");
      } else {
        // The original S_Shake/BCC/Twitch animation has no compatible native implementation.
        // Keep this separate/selectable action, but do not invent substitute transform keyframes.
        addEffect(layer,"ADBE Tile"); addEffect(layer,"ADBE Gaussian Blur 2"); addEffect(layer,"ADBE Exposure2");
      }
    } finally { app.endUndoGroup(); }
  }
  function textPreset(n) {
    var o=selectedLayer(true), layer=o.layer;
    // Mapped in source effect order. Proprietary Sapphire/BCC/Deep Glow components use the
    // documented native substitute listed in the compatibility report; entries stay separate.
    var stacks={
      1:["ADBE Cell Pattern","ADBE Glo2","ADBE Drop Shadow","ADBE Drop Shadow","ADBE Gaussian Blur 2"],
      2:["ADBE Fractal Noise","ADBE Tritone","ADBE Glo2","ADBE Drop Shadow","ADBE Drop Shadow","ADBE Gaussian Blur 2"],
      3:["ADBE Fractal Noise","ADBE Emboss","ADBE Tritone","ADBE Lens Flare","ADBE Turbulent Displace","ADBE Drop Shadow","ADBE Bevel Alpha","ADBE Glo2","ADBE Drop Shadow","ADBE Gaussian Blur 2"],
      4:["ADBE Ramp","ADBE Drop Shadow","ADBE Bevel Alpha","ADBE Glo2","ADBE Drop Shadow","ADBE Gaussian Blur 2"],
      5:["ADBE Fractal Noise","ADBE Tint","ADBE Bevel Alpha","ADBE Drop Shadow","ADBE Glo2","ADBE Drop Shadow","ADBE Drop Shadow","ADBE Venetian Blinds","ADBE Turbulent Displace","ADBE Gaussian Blur 2"]
    };
    app.beginUndoGroup("FFX Preset — Text Effect " + n);
    try {
      var chain=stacks[n], actionId="text"+n;
      for(var i=0;i<chain.length;i++) {
        var fx=addEffect(layer,chain[i]);
        applySourceAnimation(actionId,fx,chain[i]);
      }
    } finally { app.endUndoGroup(); }
  }
  function apply(id) {
    try {
      if(id === "zoomCCW" || id === "zoomCW" || id === "microwaveZoom" || id === "zoomIn" || id === "zoomOut") scaleAnimation(id);
      else if(id === "twixtorMicrowave" || id === "twixtorMain") temporalPreset(id);
      else if(id === "shakeTurbulent" || id === "shakeSkew" || id === "shakeMain") shake(id);
      else if(id === "text1") textPreset(1); else if(id === "text2") textPreset(2);
      else if(id === "text3") textPreset(3); else if(id === "text4") textPreset(4);
      else if(id === "text5") textPreset(5);
      else throw new Error("Unknown preset identifier: " + id);
    } catch(e) { alert("FFX Preset Pack\n\n" + e.toString()); }
  }
  var ui = thisObj instanceof Panel ? thisObj : new Window("palette", "FFX Preset Pack", undefined, {resizeable:true});
  ui.orientation="column"; ui.alignChildren=["fill","top"]; ui.spacing=6; ui.margins=10;
  ui.add("statictext",undefined,"FFX Preset Pack · 15 independent actions");
  ui.add("statictext",undefined,"Select exactly one compatible layer before applying.");
  for(var g=0;g<DATA.length;g++) {
    var panel=ui.add("panel",undefined,DATA[g].group); panel.orientation="column"; panel.alignChildren=["fill","top"]; panel.margins=8;
    for(var j=0;j<DATA[g].items.length;j++) {
      (function(item){ var b=panel.add("button",undefined,item[0]); b.name="ffx_"+item[1]; b.onClick=function(){apply(item[1]);}; })(DATA[g].items[j]);
    }
  }
  ui.layout.layout(true);
  if(ui instanceof Window) ui.show();
})(this);
