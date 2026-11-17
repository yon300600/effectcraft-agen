/* Generates a composition containing an imported 24-frame moving PNG sequence and an editable
   text layer. The user selects the TestAssets folder once. This only creates test material; it
   does not apply presets or imply a render has succeeded. */
(function () {
  try {
    var folder=Folder.selectDialog("Choose the FFX Preset Pack Tests/TestAssets folder");
    if(!folder) return;
    var first=new File(folder.fsName+"/moving_0001.png");
    if(!first.exists) throw new Error("moving_0001.png was not found in the selected folder.");
    var io=new ImportOptions(first); io.sequence=true;
    var footage=app.project.importFile(io);
    var comp=app.project.items.addComp("FFX Preset Pack Test",320,180,1,1,24);
    comp.layers.add(footage);
    var text=comp.layers.addText("EDITABLE TEST TEXT");
    text.name="Editable text preset target";
    var p=text.property("ADBE Transform Group").property("ADBE Position");
    p.setValue([160,90]);
    alert("Test composition created. Select the moving footage layer for Zoom, Shake and Timewarp tests; select the editable text layer for Text Effect 1–5. Save the project before testing.");
  } catch(e) { alert("Could not create test project: "+e.toString()); }
})();
