"""All the words. [[text|key]] links to a source in SRC, [[text|@page#part]] to a page here,
[[text|^page.html#part]] to the filament site. <<name>> places a drawing."""

W = "https://wiki.bambulab.com/en"
P = "https://help.prusa3d.com/article"
C = "https://www.cnckitchen.com/blog"
S = f"{W}/software/bambu-studio"
AMS_IS = "the box that holds up to four spools and feeds them to the printer"

SRC = {
    "pen": ("https://www.youtube.com/watch?v=1NO3-2myDNs", "Bart Visser on YouTube: a tool to put magnets in 3D prints"),
    "pengear": ("https://www.youtube.com/watch?v=1NO3-2myDNs&t=88s", "Bart Visser: the gear and the two arms, at 1:28"),
    "penspring": ("https://www.youtube.com/watch?v=1NO3-2myDNs&t=118s", "Bart Visser: magnets as a spring, at 1:58"),
    "penscrew": ("https://www.youtube.com/watch?v=1NO3-2myDNs&t=237s", "Bart Visser: screws too tight, at 3:57"),
    "penpole": ("https://www.youtube.com/watch?v=1NO3-2myDNs&t=276s", "Bart Visser: which way round a magnet goes, at 4:36"),
    "pengauge": ("https://www.youtube.com/watch?v=1NO3-2myDNs&t=354s", "Bart Visser: the gauge and the test buttons, at 5:54"),
    "pen2": ("https://www.youtube.com/watch?v=T5tEz0k8qsc", "Bart Visser on YouTube: the magnet pen, version 2"),
    "flex": ("https://s3files.core77.com/images/c77_webinar_series/Akaki-Kuumeri-3D-printed-flexures.pdf", "Akaki Kuumeri: 3D printed flexures (PDF)"),
    "gears": ("https://howtomechatronics.com/how-it-works/how-to-3d-print-gears-the-ultimate-guide/", "How To Mechatronics: how to 3D print gears"),
    "snapfit": ("https://formlabs.com/blog/designing-3d-printed-snap-fit-enclosures/", "Formlabs: designing snap-fit joints"),
    "hinge": ("https://www.snapmaker.com/blog/3d-printed-hinges/", "Snapmaker: 3D printed hinges"),
    "living": ("https://jlc3dp.com/blog/3d-printed-living-hinge-design", "JLC3DP: hinges that are one thin fold"),
    "cpsc": ("https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets", "US Consumer Product Safety Commission: magnets"),
    "mw-trophy": ("https://makerworld.com/en/models/1778879-kick-ass-trophy", "MakerWorld: Kick-Ass Trophy, by 3DPrintNovesia"),
    "mw-vanish": ("https://makerworld.com/es/models/1379450-magic-trick-the-vanishing-box", "MakerWorld: Magic Trick, The Vanishing Box"),
    "mw-bells": ("https://makerworld.com/models/3149171", "MakerWorld: Kettlebells, Mini Gym Edition"),
    "recipe": ("https://github.com/idvorkin-ai-tools/3d-printing-field-map/tree/main/recipe", "This site’s repo: the figure scripts"),
    "script": ("https://github.com/idvorkin-ai-tools/3d-printing-field-map/blob/main/recipe/make_solid.py", "This site’s repo: make_solid.py"),
    "larrytoml": ("https://github.com/idvorkin-ai-tools/3d-printing-field-map/blob/main/recipe/examples/larry-claw.toml", "This site’s repo: Larry’s settings"),
    "inspect": ("https://github.com/idvorkin-ai-tools/3d-printing-field-map/blob/main/recipe/inspect_figure.py", "This site’s repo: inspect_figure.py"),
    "verify": ("https://github.com/idvorkin-ai-tools/3d-printing-field-map/blob/main/recipe/verify_print.py", "This site’s repo: verify_print.py"),
    "swaptime": ("https://stdvectorbool.github.io/3dprintln/p/ams-waste", "3dprintln: what a color swap costs, on a Bambu A1"),
    "hunyuan": ("https://replicate.com/tencent/hunyuan-3d-3.6", "Replicate: Hunyuan 3D 3.6"),
    "intro": (f"{W}/p2s/manual/p2s-intro", "Bambu wiki: P2S introduction"),
    "faq": (f"{W}/p2s/manual/p2s-faq", "Bambu wiki: P2S questions and answers"),
    "box": (f"{W}/p2s/manual/acc-in-the-box", "Bambu wiki: what comes in the P2S box"),
    "first": (f"{W}/p2s/manual/first-print", "Bambu wiki: first print on the P2S"),
    "screen": (f"{W}/p2s/manual/screen-operation", "Bambu wiki: the P2S screen"),
    "detect": (f"{W}/p2s/manual/intelligent-detection", "Bambu wiki: what the P2S camera checks"),
    "exhaust": (f"{W}/p2s/manual/external-exhaust-fan-kit", "Bambu wiki: external exhaust fan kit for the P2S"),
    "tangle": (f"{W}/p2s/manual/air-printing-and-filament-tangle-detection", "Bambu wiki: air printing and tangle detection on the P2S"),
    "layer1": (f"{W}/p2s/troubleshooting/first-layer-printing-optimization-guide", "Bambu wiki: P2S first-layer guide"),
    "blob": (f"{W}/p2s/troubleshooting/hotend_blob", "Bambu wiki: clearing a blob on the P2S hotend"),
    "clog": (f"{W}/p2s/troubleshooting/clogging", "Bambu wiki: finding a clog on the P2S"),
    "maint": (f"{W}/p2s/maintenance/period-maintenance", "Bambu wiki: P2S maintenance schedule"),
    "filter": (f"{W}/p2s/maintenance/replace-air-filter", "Bambu wiki: P2S air filter"),
    "cold": (f"{W}/p2s/maintenance/cold-pull-maintenance-hotend", "Bambu wiki: P2S nozzle unclogging and cold pull"),
    "noclog": (f"{W}/knowledge-sharing/how_to_avoid_nozzle_clogs", "Bambu wiki: how to avoid clogs"),
    "nozzles": (f"{W}/filament-acc/acc/nozzles", "Bambu wiki: nozzles"),
    "amsname": ("https://us.store.bambulab.com/products/ams-2-pro", "Bambu store: AMS 2 Pro"),
    "ams2": (f"{W}/ams-2-pro/manual/intro-and-connection-guide", "Bambu wiki: AMS 2 Pro introduction"),
    "ams2care": (f"{W}/ams-2-pro/maintenance/basic-maintenance", "Bambu wiki: AMS 2 Pro maintenance"),
    "quick": (f"{S}/studio-quick-start", "Bambu wiki: Bambu Studio quick start"),
    "view": (f"{S}/view-slicing-information", "Bambu wiki: reading the sliced preview"),
    "preset": ("https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL/process", "Bambu Studio’s own preset files on GitHub (the P2S ones)"),
    "support": (f"{S}/support", "Bambu wiki: supports"),
    "paint": (f"{S}/support-painting", "Bambu wiki: painting supports"),
    "bridge": (f"{W}/filament-acc/filament/print-quality/bridging", "Bambu wiki: bridging"),
    "height": (f"{S}/layer-height", "Bambu wiki: layer height"),
    "infill": (f"{S}/fill-patterns", "Bambu wiki: infill patterns"),
    "iron": (f"{S}/parameter/ironing", "Bambu wiki: ironing"),
    "seam": (f"{S}/Seam", "Bambu wiki: seams"),
    "brim": (f"{S}/auto-brim", "Bambu wiki: brim"),
    "foot": (f"{S}/parameter/elephant-foot", "Bambu wiki: elephant foot"),
    "xy": (f"{S}/xy-hole-contour-compensation", "Bambu wiki: hole and contour compensation"),
    "colorpaint": (f"{S}/color-painting-tool", "Bambu wiki: color painting"),
    "waste": (f"{S}/reduce-wasting-during-filament-change", "Bambu wiki: wasting less when changing filament"),
    "tower": (f"{S}/parameter/prime-tower", "Bambu wiki: prime tower"),
    "text": (f"{S}/3D-Text", "Bambu wiki: 3D text"),
    "stepfile": (f"{S}/step", "Bambu wiki: STEP files"),
    "external": (f"{W}/bambu-studio/multi_color_with_external", "Bambu wiki: several colors without an AMS"),
    "skip": (f"{W}/general/skipping-objects", "Bambu wiki: skipping one object"),
    "wash": (f"{W}/filament-acc/acc/pei-plate-clean-guide", "Bambu wiki: cleaning the textured plate"),
    "badplate": (f"{W}/general/textured-PEI-plate-not-working-as-expected", "Bambu wiki: textured plate not working"),
    "nostick": (f"{W}/knowledge-sharing/first-layer-not-sticking", "Bambu wiki: first layer not sticking"),
    "plates": (f"{W}/filament-acc/acc/plates", "Bambu wiki: build plates"),
    "glue": (f"{W}/general/how-to-use-bbl-liquid-glue", "Bambu wiki: glue on the plate"),
    "quality": (f"{W}/knowledge-sharing/common-print-quality-problem", "Bambu wiki: common print problems"),
    "chute": (f"{W}/knowledge-sharing/handling-purged-filament-waste", "Bambu wiki: handling purged waste (written for the X1)"),
    "mods": (f"{W}/general/bambu-mods-to-avoid", "Bambu wiki: mods to avoid"),
    "p-model": (f"{P}/modeling-with-3d-printing-in-mind_164135", "Prusa: modeling with 3D printing in mind"),
    "p-above": (f"{P}/bad-looking-surface-above-supports_1803", "Prusa: bad surface above supports"),
    "p-fail": (f"{P}/failing-supports_1807", "Prusa: failing supports"),
    "p-walls": (f"{P}/layers-and-perimeters_1748", "Prusa: layers and perimeters"),
    "p-infill": (f"{P}/infill-patterns_177130", "Prusa: infill patterns"),
    "p-warp": (f"{P}/warping_2011", "Prusa: warping"),
    "p-string": (f"{P}/stringing-and-oozing_1805", "Prusa: stringing"),
    "p-shift": (f"{P}/layer-shifting_2020", "Prusa: layer shifting"),
    "p-under": (f"{P}/under-extrusion_2007", "Prusa: under-extrusion"),
    "p-crack": (f"{P}/layer-separation-and-splitting-fdm_1806", "Prusa: layer separation"),
    "p-ghost": (f"{P}/ghosting_1801", "Prusa: ghosting"),
    "p-cut": (f"{P}/cut-tool_1779", "Prusa: the cut tool"),
    "p-pla": (f"{P}/pla_2062", "Prusa: PLA"),
    "p-glue": ("https://blog.prusa3d.com/the-great-guide-to-gluing-and-assembling-3d-prints_44908/", "Prusa: guide to gluing prints"),
    "p-finish": ("https://blog.prusa3d.com/postprocessing-of-3d-prints-step-by-step_29270/", "Prusa: sanding and painting, step by step"),
    "p-show": ("https://blog.prusa3d.com/prints-postprocessing-showcase_8310/", "Prusa: finished models and how they were done"),
    "c-angle": (f"{C}/stop-printing-flat-the-45-secret-for-stronger-parts", "CNC Kitchen: print orientation and strength"),
    "c-layer": (f"{C}/the-influence-of-layer-height-on-the-strength-of-fdm-3d-prints", "CNC Kitchen: layer height and strength"),
    "c-begin": (f"{C}/the-beginner-3d-printing-guide-i-wish-i-had", "CNC Kitchen: beginner’s guide"),
    "c-hook": (f"{C}/how-designs-the-strongest-hook-polymaker-competition", "CNC Kitchen: the strongest hook"),
    "c-p2s": (f"{C}/bambu-lab-p2s-review", "CNC Kitchen: P2S review"),
    "c-insert": (f"{C}/tips-and-tricks-for-heat-set-inserts", "CNC Kitchen: heat-set inserts"),
    "uf": ("https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/", "University of Florida makerspace: gaps for parts that fit"),
    "openscad": ("https://openscad.org/about.html", "OpenSCAD: about"),
    "onshape": ("https://www.onshape.com/en/products/free", "Onshape: free plan"),
    "onshape3mf": ("https://www.onshape.com/en/resource-center/tech-tips/stl-vs-3mf-files-additive-manufacturing", "Onshape: STL and 3MF"),
    "makerlab": ("https://www.fabbaloo.com/news/bambu-lab-integrates-meshy-6-into-makerlab-expanding-ai-image-to-3d-capabilities", "Fabbaloo: picture to 3D in Bambu’s MakerLab"),
    "niosh": ("https://www.cdc.gov/niosh/docs/2024-103/pdfs/2024-103.pdf", "NIOSH: approaches to safe 3D printing (PDF)"),
    "epa": ("https://www.epa.gov/chemical-research/3d-printing-research-epa", "US EPA: 3D printing research"),
    "unl": ("https://ehs.unl.edu/sites/unl.edu.business-and-finance.university-operations.ehs/files/media/file/s-3D_Priniter_Safety.pdf", "University of Nebraska–Lincoln: 3D printer safety (PDF)"),
    "p-broken": (f"{P}/corrupted-3d-models-for-printing_2205", "Prusa: broken 3D models"),
    "purdue": ("https://www.purdue.edu/operations/ehs/3d-printer-safety/", "Purdue University: 3D printer safety"),
    "uga": ("https://research.uga.edu/docs/units/safety/manuals/ChemicalSafetyManual/3DPrinters.pdf", "University of Georgia: 3D printer safety (PDF)"),
    "clemson": ("https://www.clemson.edu/finops/oes/occsafetyhealth/industhygiene/programs/threedprintsafety.html", "Clemson University: 3D printing safety"),
    "matter": ("https://help.matterhackers.com/article/108-fire-safety", "MatterHackers: fire safety"),
}


def sets(*rows: tuple[str, str]) -> str:
    return '<dl class="sets">' + "".join(f'<div class="set"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + "</dl>"


def ul(*items: str) -> str:
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(*items: str) -> str:
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


# (slug, title, card line, eyebrow, description, one-sentence answer, body)
PAGES = [
    {
        "slug": "the-printer", "title": "The P2S, part by part", "eye": "THE PRINTER",
        "card": "What each part does, and a list of the words you’ll meet.",
        "one": "The printer melts a plastic string and draws your model with it, one thin layer on top of another. Everything else in the box is there to feed that string, keep it stuck down, or keep it cool.",
        "body": f'''  <p class="jump">[[Front|@the-printer#front]] · [[Back|@the-printer#back]] · [[Toolhead|@the-printer#toolhead]] · [[Numbers|@the-printer#numbers]] · [[Words|@the-printer#words]]</p>
  <h2 id="front">The front</h2>
  <<printer>>
  <p><b>AMS</b> stands for [[Automatic Material System|amsname]]. It’s {AMS_IS}. The AMS 2 Pro, which comes with the P2S Combo, can also [[dry them, up to 65&nbsp;°C|ams2]].</p>
  <p>The <b>side fan unit</b> has two jobs. For cool-running plastics like PLA it [[pulls in room air|intro]]. For hot ones like ABS it shuts the flap and sends the warm air round through a carbon filter. The P2S [[has no heater for the air inside|faq]]; the warm bed does that work.</p>
  <h2 id="back">The back</h2>
  <<back>>
  <p>The <b>spool holder</b> takes one spool at a time, for rolls the AMS can’t feed: very soft, very brittle, or too big.</p>
  <h2 id="toolhead">Inside the toolhead</h2>
  <<toolhead>>
  <p>The <b>silicone sock</b> [[keeps heat in and plastic off|intro]]. If it’s missing, the printer asks you to put it back. The <b>nozzle</b> clips out, so you can swap sizes. After a swap, tell the printer the new size on its screen.</p>
  <h2 id="numbers">Numbers worth knowing</h2>
  {sets(("Biggest print", "[[256 × 256 × 256 mm|intro]], about ten inches each way."),
        ("Hottest", "Nozzle [[300 °C, plate 110 °C|intro]]."),
        ("Power", "About [[200 watts|faq]] once a PLA print is under way. It peaks at 1,000 watts or more while it heats up."),
        ("USB stick", "[[Not in the box|faq]]. Prints start without one, but time-lapse videos and print history need it."),
        ("Most colors", "[[20|faq]], with four AMS 2 Pros and four one-spool AMS HTs. One AMS gives you four."))}
  <h2 id="words">The words</h2>
  {sets(("AMS", f"Automatic Material System: {AMS_IS}."),
        ("Bed, heatbed", "The heated table. It holds the plate with magnets."),
        ("Bridge", "A line printed across a gap, held at both ends. [[More|@which-way-up#overhangs]]"),
        ("Brim", "A flat skirt one layer thick that helps a small base stick. [[More|@first-layer#brim]]"),
        ("Build plate", "The bendy steel sheet you print on and take out."),
        ("Extruder", "The gears that push filament into the hot part."),
        ("Filament", "The plastic string on the spool. [[Which one to use|^index.html#picker]]"),
        ("Flushing, purging", "Pushing out the old color before the new one starts. [[More|@several-colors]]"),
        ("G-code", "The list of moves the slicer writes for the printer. You never need to read it."),
        ("Hotend", "The heated end that melts the plastic. The nozzle is its tip."),
        ("Infill", "The light filling inside a print. [[More|@strong-fast-pretty]]"),
        ("Layer height", "How thick each layer is. 0.2 mm is normal."),
        ("Overhang", "A part that leans out over nothing."),
        ("PEI", "The coating on the plate that plastic sticks to when hot and lets go of when cool. Short for polyetherimide."),
        ("Prime tower", "A small block printed beside your model to settle each new color."),
        ("Seam", "The faint line where each layer starts and ends."),
        ("Slicer", "The program that cuts a model into layers. Bambu’s is Bambu Studio."),
        ("Stringing", "Fine hairs between parts of a print. [[Fix it|@when-it-goes-wrong#strings]]"),
        ("Support", "Scaffolding you snap off afterwards. [[More|@which-way-up#support]]"),
        ("Walls", "The solid skin around a print. Also called perimeters."),
        ("Warping", "Corners lifting as the plastic cools and shrinks. [[Fix it|@when-it-goes-wrong#loose]]"))}''',
    },
    {
        "slug": "file-to-print", "title": "From a file to a finished print", "eye": "FILE TO PRINT",
        "card": "The steps in order, and the preview check that saves many failed prints.",
        "one": "Open the file, turn it the right way up, slice it, and drag the preview from bottom to top before you press Print. That one look catches many failures while they’re still free.",
        "body": f'''  <<route>>
  <h2 id="steps">The steps</h2>
  {ol("<b>Open the file</b> in Bambu Studio. It takes [[3MF, STL, STEP, OBJ and AMF|quick]]. Choose the P2S and the nozzle that’s fitted.",
      "<b>Choose the plate you really have.</b> The bed temperature follows from it, and a wrong choice is a [[common reason nothing sticks|nostick]].",
      "<b>Match the filament</b> to the spool in the AMS (Automatic Material System, the box that feeds the spools). [[Not sure what the spool is?|^which-spool.html]]",
      "<b>Turn the model</b> so it sits on its best face. [[Which way up?|@which-way-up]]",
      "<b>Pick a preset.</b> “0.20 mm Standard” is right for most things.",
      "<b>Turn on support</b> if parts stick out over nothing. It’s [[off by default|preset]].",
      "<b>Press Slice Plate</b> and read the preview (below).",
      "<b>Press Print Plate, then Send.</b> Leave bed leveling switched on. Bambu [[strongly recommends it|nostick]].",
      "<b>Watch the first layer.</b> Then you can go and do something else nearby.",
      "<b>Wait for it to cool</b> to [[room temperature|first]], take out the plate, and flex it. The print pops off.")}
  <h2 id="preview">Read the preview before you press Print</h2>
  <<preview>>
  {ol("<b>Drag the right slider from the bottom up.</b> Does every new piece start on the plate, on the model, or on support? If something starts in mid-air, stop.",
      "<b>Look at the first layer.</b> Is there enough touching the plate? A few small dots under a tall model means you want a brim or a wider base.",
      "<b>Look for thin parts that vanish.</b> If an ear or a sword is missing here, it’s [[too thin to print|p-model]].",
      "<b>Check the colors.</b> Is the support in odd places, such as inside a hole you can’t reach?",
      "<b>Read the totals.</b> The list shows [[time, and grams for the model, the flushed waste and the tower|view]]. If the waste is bigger than the model, see [[several colors|@several-colors]].")}
  <p>Changed something? You have to slice again before the preview is true.</p>
  <h2 id="watch">While it prints</h2>
  <p>The camera looks for [[tangled “spaghetti”, blobs on the nozzle, things left on the plate and a missing sock|detect]]. It helps, but it isn’t a guarantee. Bambu says it can raise false alarms, and it can miss a failure in black or dark plastic. Leave the light on, because the camera needs it.</p>
  <p>One of six pieces fell over? You can [[skip just that one|skip]] from the screen and let the rest finish.</p>''',
    },
    {
        "slug": "which-way-up", "title": "Which way up, and supports", "eye": "WHICH WAY UP",
        "card": "Turn the model first. Add support only for what’s left.",
        "one": "Put the biggest flat face on the plate, keep steep undersides to a minimum, and lay anything that takes a load on its side. Then add support for whatever still hangs in the air.",
        "body": f'''  <h2 id="overhangs">What can print over nothing</h2>
  <<letters>>
  <p>Each layer needs something under it. A slope works because every layer rests mostly on the last one. A <b>bridge</b> works because the string is [[held at both ends|bridge]]. A flat arm in mid-air has neither.</p>
  <<angle>>
  <p><b>Sources disagree on the limit.</b> Bambu Studio starts adding support below [[30° from flat|support]] and calls that safe for most materials. Prusa says a printer can cleanly print overhangs [[between 45 and 60 degrees|p-model]]. If the underside will be seen, aim for 45° or steeper. Thinner layers can lean further: Bambu’s own P2S presets drop the limit to [[15° at 0.08 mm|preset]].</p>
  <h2 id="turn">Turn it before you support it</h2>
  <<orient>>
  {sets(("A hook or bracket", "On its side, so the lines run around the bend."),
        ("A box", "Open side up. The floor is on the plate and nothing hangs."),
        ("A sign or badge", "Face up for crisp letters. Face down if you want the plate’s texture on the front."),
        ("A figure", "Standing on its base. Tilt it back a little if the chin and belly need a lot of support."),
        ("A ball", "Cut it in half, print both flat side down, [[then glue|@finishing#glue]]."),
        ("A tall thin thing", "Lay it down if you can. If not, add a brim: tall and thin [[shakes and falls|quality]]."))}
  <p>A slight tilt doesn’t buy much strength. In CNC Kitchen’s tests it took [[at least 45°|c-angle]] to help, and tilted prints failed when they curled off their supports.</p>
  <h2 id="support">When you do need support</h2>
  <<support>>
  <<treenormal>>
  <p>To switch it on: the Support tab, then “Enable support”. Leave the type on <b>tree (auto)</b> to start with. Then slice and look. Two switches help most:</p>
  {ul("<b>On build plate only</b> stops support from standing on the model itself, where it leaves marks.",
      "<b>Painting</b> lets you [[mark by hand|paint]] where support must go, and where it mustn’t. Use it to keep a face clean.")}
  <h2 id="remove">Getting it off</h2>
  {ol("Let the print cool.",
      "Start with your fingers. Bend the big pieces away from the model, not toward it.",
      "Use flat pliers for the rest. Grip the support close to the model and twist.",
      "Hold thin parts, like ears and tails, with your other hand while you pull.",
      "Wear eye protection for the brittle bits. They fly.",
      "Smooth what’s left with a blade or [[sandpaper|@finishing#sand]].")}
  <p>For nylon, and for support plastics that soak up water, Bambu says to do it [[within two hours|support]]. After that damp makes it harder to get off.</p>
  <p><b>Stuck fast?</b> Next time raise “Top Z distance”, the gap between support and model. <b>Ugly underside?</b> Lower it a little, or use [[three or four interface layers|p-above]]. For the cleanest result, use a [[special support filament|^filaments/supports.html]] for the interface only, with the gap set to [[zero|support]].</p>''',
    },
    {
        "slug": "strong-fast-pretty", "title": "Strong, fast or pretty", "eye": "LAYERS AND WALLS",
        "card": "Layers, walls and infill: which one to change for what you want.",
        "one": "Thinner layers make it prettier, more walls make it stronger, thicker layers make it faster. Infill matters less than people think.",
        "body": f'''  <<cutaway>>
  <h2 id="recipes">Start here</h2>
  <p>These are our starting points for PLA with the normal 0.4 mm nozzle, built from the sources below. The first is [[Bambu’s own preset|preset]].</p>
  {sets(("Everyday", "0.20 mm layers, 2 walls, 15% infill. Change nothing."),
        ("Pretty: a figure", "0.12 mm layers, 2 walls, 10–15% infill. Our 100 mm figures took 6 to 8 hours."),
        ("Strong: a hook", "0.20 mm layers, 4 or 5 walls, 20–25% gyroid infill, and [[lying down|@which-way-up#turn]]."),
        ("Fast: a test", "0.28 mm layers, 2 walls, 10% infill."))}
  <h2 id="layers">Layer height: looks and time</h2>
  <<dome>>
  <p>For a 0.4 mm nozzle the sensible range is about [[0.08 to 0.28 mm|height]]. Thin layers don’t make it stronger. In CNC Kitchen’s hook tests, everything from [[0.05 to 0.2 mm held about the same|c-layer]], and anything thicker got weaker. The best-looking overhangs came at 0.15 mm, not at the thinnest.</p>
  <p>Only the top of the model is curved? Use <b>variable layer height</b>. It makes [[thin layers just where they show|height]] and thick ones elsewhere.</p>
  <h2 id="walls">Walls: strength</h2>
  <p>Prusa says strength is [[mostly set by the walls|p-walls]], and CNC Kitchen finds [[more walls beat more infill|c-begin]]. In a hook, the wall lines [[run the same way as the pull|c-hook]]. That’s where plastic does the most good.</p>
  <h2 id="infill">Infill: something to stand on</h2>
  <p>Infill holds up the top surface and stops the walls from buckling. Beyond a point, more gives you [[less and less|c-begin]], and very dense infill makes big prints [[more likely to warp|quality]].</p>
  {sets(("Grid", "Bambu’s default at 0.20 mm. Quick, but its lines [[cross in the same layer|infill]], so the nozzle can scrape and rattle."),
        ("Gyroid", "Wavy, never crosses itself, and [[holds in every direction|infill]]. A good choice when in doubt."),
        ("Lightning", "Almost empty. It [[only holds up the roof|p-infill]]. For display pieces, not for hooks."))}
  <h2 id="looks">Small things that show</h2>
  {sets(("The seam", "Every layer starts somewhere and leaves a dot. Set the seam to [[Back|seam]] and turn that side to the wall."),
        ("Flat tops", "<b>Ironing</b> runs the hot nozzle over the top again to smooth it. It’s [[only for flat tops|iron]], and it takes longer."),
        ("Detail", "A 0.2 mm nozzle draws finer lines, and is [[much slower|waste]] to push plastic through."),
        ("Speed", "The Silent, Sport and Ludicrous modes on the screen change how fast it moves. Ludicrous can move plastic through [[faster than it melts|quality]]."))}''',
    },
    {
        "slug": "first-layer", "title": "First layer: sticking and letting go", "eye": "FIRST LAYER",
        "card": "Wash the plate, pick the right plate, wait for it to cool.",
        "one": "Won’t stick? Wash the plate with dish soap and hot water, and don’t touch the middle. Won’t let go? Wait until it’s fully cool, then flex it.",
        "body": f'''  <h2 id="wash">Wash it properly</h2>
  <<water>>
  {ol("Take the plate out. Hold it by the edges.",
      "Warm water, plain dish soap, a sponge. Avoid soap with [[oils or moisturizer|wash]].",
      "Rinse, and look at how the water sits.",
      "Dry with a clean paper towel.")}
  <p><b>Soap or alcohol?</b> Sources differ. Bambu’s plate guide prefers soap, because on a textured plate alcohol [[may just spread the oil|wash]]. Its P2S first-layer page [[suggests alcohol|layer1]], and so does [[Prusa|p-warp]]. We’d wash with soap whenever sticking fails, and use alcohol for a quick wipe between prints. Never use [[acetone|wash]]; it ruins the coating.</p>
  <h2 id="look">What a good first layer looks like</h2>
  <<squish>>
  <p>The P2S measures the plate itself before a print, so you rarely set this by hand. If the whole layer looks too high or too low, [[wipe the nozzle clean and run the bed leveling|layer1]] in Settings, Calibration. Small wrinkles don’t matter.</p>
  <h2 id="stick">It won’t stick</h2>
  <p>In this order:</p>
  {ol("Wash the plate. Bambu says this [[solves most sticking problems|nostick]].",
      "Check the plate type in Bambu Studio. The wrong one means the [[wrong bed heat|nostick]].",
      "Add a brim.",
      "Run the bed leveling again.",
      "Raise the plate temperature [[a little|wash]]. With PLA, too much can cause clogs and a bulging base.",
      "Turn the plate over and [[try the other side|badplate]].")}
  <h2 id="brim">The brim</h2>
  <p>A <b>brim</b> is one flat layer around the base that [[gives it more to hold on with|brim]]. Bambu Studio adds one by itself when it thinks the shape needs it. Force it on for tall thin things, tiny feet and sharp corners. You peel it off afterwards. If that’s fiddly, paint small “brim ears” on just the corners.</p>
  <h2 id="off">It won’t come off</h2>
  {ol("Wait. As the plate cools, the print lets go. Taking it off warm can [[bend the print or harm the plate|first]].",
      "Take the plate out and flex it gently, both ways.",
      "Still stuck? Slide the scraper in flat, at a corner, pushing away from your hand. The blade [[comes in the box|box]]; the handle is a model stored on the printer, and makes a good first print.",
      "For PETG, a thin layer of glue beforehand [[makes it let go more easily|glue]].")}
  <p>On the <b>smooth</b> plate, anything except PLA [[needs glue first|glue]], or it can take the coating with it. The filament site has [[more on plates and glue|^basics.html#plates]].</p>
  <h2 id="foot">The bottom edge bulges</h2>
  <p>That’s called <b>elephant foot</b>. The first layer is pressed flat and [[spreads a little|foot]]. On a figure you’ll never notice. On a part that must fit, sand the edge, or raise “Elephant foot compensation” in the Quality settings. The P2S preset starts at [[0.15 mm|preset]].</p>''',
    },
    {
        "slug": "when-it-goes-wrong", "title": "When it goes wrong", "eye": "FAILURES",
        "card": "Find your failure in the drawings. Causes are listed most likely first.",
        "one": "Find the picture that looks like yours. Start with a clean plate, dry filament and the standard preset, because those three are behind a lot of what follows.",
        "body": "",
    },
    {
        "slug": "several-colors", "title": "Several colors, and the waste", "eye": "SEVERAL COLORS",
        "card": "Why a small colorful print can waste more than it weighs, and how to cut that.",
        "one": "The printer has one nozzle, so it must flush out the old color at every swap. Cut the number of swaps and you cut the waste and the time.",
        "body": f'''  <p>The colors come from the <b>AMS</b> (Automatic Material System), {AMS_IS}. For each swap the printer [[cuts the filament, pulls it back, feeds the next one and flushes|waste]] until the color is clean. The flushed bits drop out of the chute at the back. Then a little more goes into the <b>prime tower</b>, a block beside your model.</p>
  <h2 id="swaps">Count the swaps</h2>
  <<swaps>>
  <p>A layer with four colors needs [[three swaps|waste]], and so does the next one, all the way up.</p>
  <<wastebars>>
  <p><b>Swaps take time too: roughly 1 to 1.5 minutes each,</b> even with the AMS. So that cube’s 153 swaps add about three hours of changing colors. Treat it as a rough figure, since we found no official number for the P2S. It comes from [[one careful test|swaptime]] of Bambu Studio’s own time estimates, on a smaller Bambu printer.</p>
  <h2 id="less">Waste less, best first</h2>
  {ol("<b>Lay it flat.</b> Bambu laid one tall thin 35 g part on its side and saved [[almost 180 g of plastic and 11 hours|waste]].",
      "<b>Print several at once.</b> Each swap serves the whole plate, so six copies waste [[about the same as one|waste]].",
      "<b>Put the color near the bottom.</b> The tower only has to reach the last swap. Flipping one part cut its tower from [[14.8 g to 9 g|waste]].",
      "<b>Use fewer colors per layer.</b> Print the eyes and the hat separately, and [[glue them on|@finishing#glue]].",
      "<b>Flush into something useful.</b> “Flush into objects’ infill” [[hides the waste inside|waste]]. Skip it for white or see-through walls, where it can show. Flushing into support is already on.",
      "<b>Use thicker layers,</b> if the look allows.",
      "<b>Trim the flush.</b> In Flushing Volumes, set the multiplier to [[0.9, then 0.8|waste]]. Test on something small. Tinted layers mean you went too far.")}
  <p>Going from dark to light needs the most flushing, so a black and white print is the worst case.</p>
  <h2 id="paint">Putting color on a model</h2>
  {sets(("Already colored", "Many 3MF files come with colors. Match each one to a slot in the AMS."),
        ("Paint it", "Bambu Studio has a [[paint tool|colorpaint]] with a brush, a fill bucket and a height range."),
        ("Change at a height", "In the preview, right-click the “+” on the layer slider and [[add a filament change|view]]. Perfect for signs: one swap in all."),
        ("No paint at all", "[[Silk, dual-color and color-changing spools|^filaments/color.html]] give you color with no swaps."))}
  <p><b>No AMS?</b> The P2S can [[pause and ask you to change the spool by hand|external]]. That needs printer firmware 01.02.00.00 and Bambu Studio 2.5.2.65, or newer. Fine for two swaps, tiring for fifty.</p>
  <h2 id="bin">The bits at the back</h2>
  <p>Put a big bin under the chute and empty it. Check the chute is clear before a long print. Don’t fit a cover or a duct: Bambu has seen those [[jam the chute and spoil prints|mods]].</p>''',
    },
    {
        "slug": "make-a-model", "title": "Making your own model", "eye": "YOUR OWN MODELS",
        "card": "Describe it, start from a picture, or measure and draw. And which file to ask for.",
        "one": "Start from a picture for a figure. Measure and draw, or describe it with exact sizes, for anything that must fit. Check whether somebody has already made it first.",
        "body": f'''  <h2 id="which">Which way?</h2>
  {sets(("A figure or animal", "[[From a picture|@make-a-model#picture]]. Good shapes, no exact sizes. [[How we made Larry|@real-life]] shows every step."),
        ("A simple useful part", "[[Describe it|@make-a-model#describe]] with real measurements."),
        ("A part that must fit", "[[Measure and draw|@make-a-model#draw]]."),
        ("A name or a sign", "Bambu Studio has a [[3D text tool|text]]. Nothing else needed."),
        ("Something common", "Look on MakerWorld or Printables first. Check the license if you plan to sell or share it."))}
  <h2 id="describe">Describe it</h2>
  <p>[[OpenSCAD|openscad]] is a free program that builds a shape from a short written script. That makes it a good match for an AI chat: you describe the part, it writes the script, and you change a number when it’s wrong.</p>
  <div class="fix"><p class="sym">A request that works</p><p>“Write OpenSCAD for a wall hook. Back plate 60 × 30 × 5 mm, two holes for 4 mm screws, 40 mm apart. The arm sticks out 35 mm and is 10 mm thick, with a lip at the end. Put every size in a named variable at the top. It will be printed lying on its side with no support.”</p></div>
  <p>Say what it’s for, give every size in millimeters, and say which way up it prints. Then look at the shape before you trust it. Chat programs can get holes and angles wrong while sounding sure.</p>
  <h2 id="picture">From a picture</h2>
  <p>An image-to-3D service turns one picture into a shape, and guesses the sides you can’t see. Bambu’s own site, MakerLab, [[does this|makerlab]] with a choice of engines. In a March 2026 test it took about four minutes, and could cut the result down to four printable colors. That tester’s verdict matches ours: good for living shapes, not for exact parts.</p>
  <p>What we’ve learned from our own figures:</p>
  {ul("<b>Fix the picture, not the model.</b> Ten more tries at the drawing beat an hour of repair.",
      "One subject, plain background, seen from the front and slightly to one side.",
      "Ask for <b>chunky parts that touch</b>: arms against the body, a thick tail resting on the ground, no thin whiskers or straps.",
      "Give it a <b>flat, solid base</b>, with both feet fully on it.",
      "Turn the result around. The back is a guess, and it’s where the strange things are.",
      "Zoom in on the feet in the preview. Ours have hovered half a millimeter above the base.",
      "Anything thinner than about 1.2 mm can snap while you take the support off.")}
  <p>Only upload pictures you have the right to use, and think twice before uploading a photo of a person.</p>
  <p>We did all of this for real: [[how we made Larry|@real-life]], step by step, with the scripts.</p>
  <h2 id="draw">Measure and draw</h2>
  <p>Get <b>calipers</b>, the sliding ruler that measures to a tenth of a millimeter. Measure three times, in different places. Then draw it in a CAD program, which is drawing software that works with exact sizes.</p>
  {sets(("Tinkercad", "Free, in the browser. You stack and subtract simple blocks. The easiest start."),
        ("Onshape", "In the browser, exact and powerful. The [[free plan|onshape]] is for non-commercial work, and your drawings are public."),
        ("OpenSCAD", "Free. You write the shape instead of drawing it."))}
  <p>Print a thin slice of the part first, just the bit with the holes. It takes ten minutes and saves you the four-hour version. Then read about [[gaps for parts that fit|@finishing#fit]].</p>
  <h2 id="files">Which file to ask for</h2>
  <<mesh>>
  {sets(("STL", "Only the shape, as [[triangles|c-begin]]. No colors, no settings. Works everywhere."),
        ("3MF", "The shape, plus [[colors and print settings|c-begin]] if the maker saved them. Best for printing."),
        ("STEP", "The real [[curves and sizes|stepfile]]. Best if you want to change the part."))}
  <p>STEP doesn’t print better. Bambu Studio [[turns it into triangles too|stepfile]]. A 3MF may carry somebody else’s settings for another printer, so check the preset before you slice.</p>''',
    },
    {
        "slug": "mechanisms", "title": "Mechanisms: parts that move", "eye": "MECHANISMS", "js": "mechanisms.js", "checked": "25 December 2026",
        "card": "Springs, magnets, gears, clips and hinges, with two drawings you can work.",
        "one": "Five small ideas make most printed things move. Print one alone, get it right, and then build around it.",
        "body": f'''  {sets(("Snap to one of two ends", "[[A bent spring|@mechanisms#spring]]."),
        ("Come back when you let go", "[[Two magnets that push apart|@mechanisms#magnets]]."),
        ("Move two parts at once", "[[A gear between two toothed bars|@mechanisms#gears]]."),
        ("Click shut", "[[A clip|@mechanisms#clip]]."),
        ("Fold open", "[[A hinge|@mechanisms#hinge]]."))}
  <h2 id="spring">A spring that snaps to both ends</h2>
  <<bow>>
  <p>This is what holds [[our card case|@on-the-bench#case]] open or shut. The curved strip is squeezed the most in the middle, so it always pushes the slider on to one end.</p>
  {ul("<b>A size to start from:</b> a strip [[0.75 mm thick and 40 mm long|flex]], at least 10 mm wide, whose end moves 5 mm. The one in our case bends more gently, so it could be thicker: 1.4 mm thick and 10 mm wide.",
      "<b>Print it on its edge,</b> so the lines of plastic run along the strip and not across it.",
      "<b>Don’t leave it bent hard.</b> After a day it [[won’t spring all the way back|flex]]. Give it a stop, so it can’t bend too far.",
      "<b>Print spares</b> in two thicknesses. They take minutes, and one will feel right.")}
  <h2 id="magnets">Magnets as a spring</h2>
  <p>Turn two magnets so they push each other away, and you have a spring that never touches anything. Bart Visser used that [[for the button of a pen|penspring]] that sets small magnets into prints. The drawing in the next part shows it working.</p>
  {ul("<b>Measure the push first.</b> They printed [[a small gauge and a test button|pengauge]] before the real pen.",
      "<b>Mark which way round.</b> A magnet put in backwards pulls where it should push. A [[stick with a plus and a minus end|penpole]] tells you before the glue does.",
      "<b>Keep loose magnets away from children.</b> Swallowing two or more can cause [[serious, sometimes fatal injuries|cpsc]].")}
  <h2 id="gears">A gear between two bars</h2>
  <<pen>>
  <p>One push, two movements. The button moves one toothed bar down, the gear turns, and the other bar goes up. In [[the magnet pen|pengear]] the tube presses the new magnet into its hole while the magnet that held it backs away. So it lets go.</p>
  {ul("<b>Teeth must be the same size</b> on every part that meshes. Gear programs call that the module.",
      "<b>Lines come out a little fat,</b> so gears bind. The author of [[a long gear test|gears]] shrank theirs by 0.15 mm in the slicer. Test a pair to find your number.",
      "<b>Start with straight teeth.</b> V-shaped ones ran quieter in [[the same test|gears]], but they’re harder to put together.",
      "<b>Stuck? Loosen the screws first.</b> A [[quarter turn too much|penscrew]] was enough to jam the pen.")}
  <p>Want to print the pen? There’s [[a newer version|pen2]], and its maker sells the files.</p>
  <h2 id="clip">A clip that clicks</h2>
  <<clip>>
  {ul("<b>Print the arm lying down.</b> Printed standing up, it can stretch only [[about half as far|snapfit]] before it breaks.",
      "<b>Make it thicker at the root</b> and [[thinner toward the hook|snapfit]]. Round the inside corner, because that’s where it cracks.",
      "<b>Slope the front of the hook,</b> so it slides in. Slope the back too if you want to open it again.",
      "<b>Let something stiff go in first.</b> [[Our card case|@on-the-bench#case]] taught us that one.")}
  <h2 id="hinge">A hinge</h2>
  <<hinge>>
  {ul("<b>Leave [[0.2 to 0.3 mm|hinge]]</b> between the pin and the part around it. Less, and they melt together.",
      "<b>Lay the pin flat</b> on the plate. A standing pin snaps between two layers.",
      "<b>Stuck only at the bottom?</b> The first layers [[bulged into the gap|hinge]]. [[Fix the bulge|@first-layer#foot]], or slope the bottom edge.",
      "<b>For a few folds,</b> a thin strip will do. Make the lines [[run across the fold|living]], from one side to the other, and try a sample first.")}''',
    },
    {
        "slug": "real-life", "title": "In real life: two raccoons", "eye": "IN REAL LIFE",
        "card": "Two real figures, from a drawing to the plate. Every step, with pictures, costs and the scripts.",
        "one": "Each drawing became a printable figure for about 30 cents plus plastic. The AI did most of the work, and the part that matters is fixing the shape before you print.",
        "body": f'''  <p>Larry is Igor’s AI helper, drawn as a raccoon. The other raccoon is Igor. An AI did the drawings, the shapes and the repairs, and Igor approved the pictures. Here’s Larry step by step, then [[what was different for Igor|@real-life#igor]].</p>
  <h2 id="draw">1. Redraw him as a print</h2>
  <div class="trio two-up">
    <figure><img src="img/larry-1-character.webp" width="520" height="520" alt="Larry in color: a raccoon with round wire glasses, a gray beard, a tweed waistcoat and one red lobster claw"><figcaption>The drawing we had</figcaption></figure>
    <figure><img src="img/larry-2-drawing.webp" width="520" height="520" alt="Larry redrawn as an all-white knitted figurine on a flat base with 2027 on it, one paw on his hip"><figcaption>Redrawn to be printed</figcaption></figure>
  </div>
  <p>We gave an AI picture model the color drawing and this request. Each try cost about a cent.</p>
  <div class="fix"><p class="sym">The request</p><p>“Product photo of a 3D-printed figurine in one single color matte white PLA plastic, pure white background, slight front three-quarter view, whole figure in frame. Hand-knitted wool sculpted in relief with neat chunky stitches. Everything chunky and touching, no thin or floating parts. Stands on a low flat rounded base plate, with chunky block numbers reading exactly 2027.”</p></div>
  <p>Then we changed one thing at a time. The thing in his hand went, and the paw moved to his hip, where it touches.</p>
  <h2 id="shape">2. Turn the picture into a shape</h2>
  <figure class="shot"><img src="img/larry-raw.webp" width="900" height="594" loading="lazy" alt="Six gray views of the raw 3D shape: front, side, back and from below"><figcaption>The raw shape from six sides. The back is the model’s guess.</figcaption></figure>
  <p>[[Hunyuan 3D 3.6|hunyuan]], run on Replicate, took about three minutes and 30 cents. We asked for the shape only, with no colors. We also tried Rodin, which lost most of the knitting and came back in 69 loose pieces.</p>
  <h2 id="solid">3. Make it solid</h2>
  <p>The raw shape looks finished and isn’t. The glasses floated off his face, the beard and moustache had gaps behind them, and his feet hovered half a millimeter above the base.</p>
  <div class="trio two-up">
    <figure><img src="img/larry-glasses-before.webp" width="540" height="540" loading="lazy" alt="Close-up from the side: a thin rope-like glasses rim standing away from the face"><figcaption>Before: a thin hoop off the face</figcaption></figure>
    <figure><img src="img/larry-glasses-after.webp" width="540" height="540" loading="lazy" alt="The same close-up: the rim is thicker, and a wall joins its lower half to the cheek"><figcaption>After: thicker, and joined below</figcaption></figure>
  </div>
  <p>[[make_solid.py|script]] fixed that in about six minutes. It thickens the glasses, fills the gaps, joins the feet and the numbers to the base, and saves one solid body. The [[settings for Larry|larrytoml]] are a short list of where the trouble was.</p>
  <h2 id="slice">4. Slice it</h2>
  <div class="photo-gap"><b>Picture to come</b><span>Larry in Bambu Studio’s preview, with his supports</span></div>
  <p>In Bambu Studio we changed only two things from the preset: supports on, and infill at 10%.</p>
  {sets(("Printer", "P2S, 0.4 mm nozzle, textured plate"),
        ("Preset", "0.20mm Standard, with Bambu PLA Basic"),
        ("Walls, infill", "2 walls, 10% grid"),
        ("Supports", "Tree, automatic, allowed to stand on the figure"),
        ("80 mm tall", "<b>2 hours 48 minutes, about 40 g</b>, supports included"),
        ("100 mm tall", "8 hours 11 minutes and 64 g, because we sliced that one with finer 0.12 mm layers"))}
  <h2 id="print">5. Print it</h2>
  <div class="photo-gap"><b>Photo to come</b><span>Larry on the plate, with his supports still on</span></div>
  <p>He’s red because red was the spool on the printer. One color also means [[no swaps|@several-colors#swaps]].</p>
  <h2 id="off">6. Take the supports off</h2>
  <div class="photo-gap"><b>Photo to come</b><span>Half the supports off, then Larry finished, beside something for size</span></div>
  <p>Go gently at the mustache tips and at the ear beside the claw.</p>
  <h2 id="igor">The other raccoon: Igor</h2>
  <div class="trio">
    <figure><img src="img/igor-1-character.webp" width="520" height="520" loading="lazy" alt="Igor in color: a raccoon with big rainbow glasses and a green shirt, typing on a laptop"><figcaption>The drawing we had</figcaption></figure>
    <figure><img src="img/igor-2-drawing.webp" width="520" height="520" loading="lazy" alt="Igor redrawn as an all-white knitted figurine, paws on hips, on a base with 2027 on it"><figcaption>Redrawn to be printed</figcaption></figure>
    <figure><img src="img/igor-3-model.webp" width="520" height="520" loading="lazy" alt="The finished 3D model of Igor, seen from the front and slightly to one side"><figcaption>The 3D model</figcaption></figure>
  </div>
  <p>Same steps, same scripts. Three things were different:</p>
  {ul("<b>Give the AI the character.</b> Without the drawing to copy, the raccoon came out chubby. With it, and with “big head, small slim body” in the request, he looked like himself.",
      "<b>Ask for thick glasses.</b> We asked for heavy rims lying flat on his face, so they needed far less repair than Larry’s thin ones.",
      "<b>Check the back.</b> The 3D model had never seen it, so it invented a strap around his head. The script removed it and knitted over the mark.")}
  <div class="trio two-up">
    <figure><img src="img/igor-back-before.webp" width="520" height="520" loading="lazy" alt="Igor’s raw shape from behind, with a strap around the back of the head"><figcaption>Before: an invented strap</figcaption></figure>
    <figure><img src="img/igor-back-after.webp" width="520" height="520" loading="lazy" alt="Igor’s finished model from behind, with knitting where the strap was"><figcaption>After: just knitting</figcaption></figure>
  </div>
  <p>He printed with exactly the settings above, also 80 mm tall: <b>2 hours 5 minutes, about 31 g</b>. Same settings, different shape, and Larry needs 43 minutes more.</p>
  <div class="photo-gap"><b>Photo to come</b><span>Both raccoons, printed, side by side</span></div>
  <h2 id="use">What they’re good for</h2>
  <div class="callout off"><p><b>These prints aren’t food safe.</b> Food and germs stay in the grooves between the layers, out of a sponge’s reach. [[More on food|^basics.html#food]].</p></div>
  <p><b>Igor’s take:</b> so far it’s mostly toys, and some of it ends up as filament trash. The plastic is not quite the optimal material: often leather’s better, or metal’s better, or wood’s better. What’s great about this is the ease of use. You can set it and forget it. But it’s not quite the ideal application yet.</p>
  <h2 id="scripts">The scripts</h2>
  <p>Claude wrote them for these figures. They’re [[free to look through|recipe]], but they aren’t a finished product: expect to set the numbers for your own figure by hand, and to need about 3 GB of free memory.</p>
  {ul("[[inspect_figure.py|inspect]] draws the shape from every side, and slices through it.",
      "[[make_solid.py|script]] does the repairs.",
      "[[verify_print.py|verify]] checks the finished file and estimates the plastic.")}''',
    },
    {
        "slug": "finishing", "title": "Gluing, sanding, painting, fitting", "eye": "FINISHING",
        "card": "Join it, smooth it, color it, and leave the right gap so parts fit.",
        "one": "Superglue joins almost anything you print. Sand wet, prime before you paint, and leave about 0.2 mm on each side between parts that must fit together.",
        "body": f'''  <p class="jump">[[Fit|@finishing#fit]] · [[Glue|@finishing#glue]] · [[Sand|@finishing#sand]] · [[Paint|@finishing#paint]] · [[Screws|@finishing#screws]]</p>
  <h2 id="fit">Gaps for parts that fit</h2>
  <p>Printed holes come out [[a little too small|c-insert]]. If you draw a 10 mm peg for a 10 mm hole, it won’t go in. The space you leave is called <b>clearance</b>. Many people say tolerance.</p>
  <<fit>>
  <p><b>Sources disagree a bit.</b> Prusa says to leave [[at least 0.3 mm|p-model]] for parts that move. On a P2S, CNC Kitchen printed a test with pins already in their holes, and most came loose [[down to 0.2 mm|c-p2s]]. We found no fit table from Bambu for the P2S. So print a test piece with a few gaps, once for each plastic, and write down your winner.</p>
  {ul("Slope the edge of the peg or hole. That [[guides it in|uf]].",
      "Keep the joint off the first layer, where the [[bottom edge bulges|@first-layer#foot]].",
      "Holes always tight? Bambu Studio can open them all up with [[XY hole compensation|xy]]. Start at 0.1 mm.")}
  <h2 id="glue">Glue</h2>
  {sets(("Superglue", "The first thing to try. It [[works on PLA, PETG, ABS and ASA|p-glue]], grips in seconds and needs 8 to 24 hours for full strength."),
        ("Two-part epoxy", "Slower and stronger. It fills gaps, so use it when the faces don’t quite meet."),
        ("Acetone", "Melts ABS and ASA together. It [[does nothing to PETG|p-glue]]."))}
  {ol("Try the parts together dry.",
      "Sand both faces lightly and wipe off the dust. Glue likes [[clean and level|p-glue]].",
      "Use a small amount. Press and hold.",
      "Leave it in open air. In a closed box, superglue leaves a [[white frost|p-glue]] on the plastic.")}
  <p><b>Careful:</b> superglue sticks skin at once, and its fumes sting. Open a window. Keep it off [[cotton and wool|p-glue]], where it can get hot enough to burn you.</p>
  <p><b>Too big for the plate?</b> Bambu Studio can cut a model in two. Prusa’s guide shows the idea: [[add pegs|p-cut]] as you cut, so the halves line up.</p>
  <h2 id="sand">Sand</h2>
  <p>Sand by hand and keep it wet. PLA [[softens and smears|p-show]] if it gets warm, and water also keeps the dust out of the air. Start around 180 to 250 grit, then go finer. If you plan to sand hard, print [[at least 20% infill|p-finish]] or an extra wall, so you don’t go through.</p>
  <p>To lose the layer lines completely, use filler: a spray for lines, [[car body filler|p-finish]] for gaps. Let it dry, sand, repeat. Or coat it with [[thin epoxy resin|p-show]], and wear gloves. Acetone won’t smooth PLA, and the solvents that do are [[for labs only|p-pla]].</p>
  <h2 id="paint">Paint</h2>
  {ol("Sand, and wipe clean.",
      "Spray a thin coat of primer from [[about 20 cm|p-finish]]. It shows every bump you missed.",
      "Sand the bumps with 400 grit. Prime again.",
      "Use acrylic paint in thin layers. Let each one dry. Start with the [[hardest places to reach|p-finish]].",
      "Finish with a clear coat, matte or glossy, to protect it.")}
  <p>Spray outside or with a strong fan, and wear a mask made for paint. For a figure, matte plastic with only the eyes painted is a quick finish we like.</p>
  <h2 id="screws">Screws that last</h2>
  <p>A screw straight into plastic works a few times, then the thread is gone. A <b>heat-set insert</b> is a small brass thread you melt into the hole with a soldering iron. For PLA set the iron to [[about 225 °C|c-insert]]. Melt it 90% of the way in, then press it flush with something flat and cool.</p>''',
    },
    {
        "slug": "care", "title": "Care and safety", "eye": "CARE",
        "card": "What to clean and when, clearing a clog, fumes, and fire.",
        "one": "Wash the plate often, oil the rods every month or two, and clear clogs with a cold pull. Stay home while it prints, and put a smoke alarm in the room.",
        "body": f'''  <p class="jump">[[When|@care#when]] · [[Clogs|@care#clogs]] · [[Fumes|@care#fumes]] · [[Fire|@care#fire]] · [[Burns|@care#burns]]</p>
  <h2 id="when">What to do, and when</h2>
  {sets(("Every print", "Look: is the plate empty, clean and seated? Is the chute clear?"),
        ("When it stops sticking", "[[Wash the plate|@first-layer#wash]]."),
        ("Every 1 to 3 months", "Clean and oil the X and Y rods. [[Monthly|maint]] if you print five hours a day or more, every two months for one to five hours, every three for less. The printer’s screen [[shows a bar|screen]] for it."),
        ("Every 3 to 5 months", "Clean the lead screws that lift the bed, and [[grease them|maint]]."),
        ("Every month", "A cold pull. Bambu [[suggests it|noclog]] to stop clogs before they start."),
        ("When the beads turn purple", "Change the [[drying beads|ams2]] in the AMS. (AMS is the Automatic Material System, the box that feeds the spools.)"),
        ("After 1,440 print hours", "Change the [[carbon air filter|filter]]."),
        ("When it’s worn", "The nozzle wiping pad, the silicone sock and the filament cutter wear out. Spares of all three [[come in the box|box]]."))}
  <<oil>>
  <p>Switch the printer off and unplug it before you wipe the rods or open anything. To grease the lead screws you do need it on for a moment, to move the bed; the [[Bambu guide|maint]] shows when.</p>
  <h2 id="clogs">Clearing a clog</h2>
  <p>Signs: thin or missing lines, clicking, or a nozzle that moves and leaves nothing. Stop the print first.</p>
  {ol("<b>Is it the nozzle or the gears?</b> With the nozzle cold, unclip it and feed filament through with the button on the screen. If it [[comes out freely|clog]], the nozzle is blocked. If it doesn’t, the gears are.",
      "<b>Needle.</b> Heat the nozzle to [[220 °C for PLA|cold]] and work the thin cleaning needle up and down from below.",
      "<b>Cold pull.</b> On the screen, open Toolbox, then [[Nozzle Cold Pull Maintenance|cold]]. It walks you through.",
      "<b>Repeat</b> until the tip of the filament comes out clean. If it never does, fit a new nozzle.")}
  <<coldpull>>
  <p class="safety"><b>Wear heat-proof gloves and keep your face away.</b> Pressure can build up behind a clog and [[spray melted plastic|cold]].</p>
  <p>Clogs start with damp or dirty filament, a nozzle that’s too cool, or [[PLA getting soft in a warm box|quality]]. If the room is hot, open the door for PLA. After plastics with carbon or glass fiber, clean the nozzle more often.</p>
  <h2 id="fumes">Fumes</h2>
  <p>All melted plastic gives off some vapor and very fine particles. For fine particles, PLA and PETG are [[at the low end, and ABS, ASA and nylon at the high end|unl]].</p>
  <p><b>On a P2S, know this:</b> the carbon filter works when the air goes round inside, for the hot plastics. For PLA and PETG the fan [[blows room air in, and it leaves through the back|intro]]. CNC Kitchen points out that this air [[isn’t filtered|c-p2s]]. So the room needs fresh air even for PLA.</p>
  {ul("Keep the printer out of bedrooms and rooms where you sit for hours. US workplace-safety advice is to [[spend less time near it|niosh]].",
      "Open a window, or run an air purifier with a HEPA filter, the kind that catches fine particles.",
      "After ABS or ASA, leave the door shut for [[about 20 minutes|niosh]].",
      "Children may be [[more sensitive|epa]], and the health studies so far only cover adults.")}
  <p>Bambu sells an [[exhaust fan kit|exhaust]] that sends the air outside. The filament site has [[the details, plastic by plastic|^basics.html#fumes]], and what to know about [[food|^basics.html#food]].</p>
  <h2 id="fire">Fire</h2>
  <p>A printer is a heater that runs for hours. Here’s the advice we found, strictest first:</p>
  {ul("Purdue University: [[never leave it unattended|purdue]] while it runs.",
      "University of Georgia: not [[unattended for an extended period|uga]], because some heated beds have caught fire.",
      "Clemson University: unattended only if it has an [[overheat sensor|clemson]], with a smoke alarm and an extinguisher nearby.",
      "MatterHackers, a printer shop: treat it [[like an oven|matter]]. You needn’t watch every minute, but don’t leave the house.")}
  <p>We couldn’t find a statement from Bambu about leaving a P2S to print alone, so we can’t tell you it’s fine. Our advice:</p>
  {ol("Be at home and awake for it. Run long prints in the daytime.",
      "Put a working smoke alarm in the room, and an extinguisher rated for electrical fires where you can reach it.",
      "Stand it on something solid, with [[nothing that burns|purdue]] around it. No curtains, no paper, no spray cans.",
      "Plug it straight into the wall. It can draw [[over 1,000 watts|faq]] while it heats.",
      "Turn on the checks for [[spaghetti and nozzle clumping|detect]]. They’re there to protect the print and the machine. They aren’t a fire alarm.",
      "Smell burning, or see a damaged cable? Switch it off at the wall and don’t use it again until you know why.")}
  <h2 id="burns">Burns and pinches</h2>
  <p>The nozzle typically runs at [[190 to 260 °C|niosh]], and the plate can be hot enough to burn too. Keep hands out while it moves. Let things cool before you touch them, or wear gloves.</p>''',
    },
    {
        "slug": "on-the-bench", "title": "On the bench: lessons and wishes", "eye": "ON THE BENCH", "checked": "25 December 2026",
        "card": "What a card case with moving parts taught us, and what Igor wants to print next.",
        "one": "Print the small piece that decides the fit first. Then print the big part.",
        "body": f'''  <h2 id="case">A card case with moving parts</h2>
  <figure class="shot"><img src="img/card-case.webp" width="780" height="710" loading="lazy" alt="Drawing of a blue card case: a red button that pulls up, and a pink one that pushes down"><figcaption>Two ways to open it. The deck rises when you slide the button.</figcaption></figure>
  <p>It holds a bare deck of cards and lifts it with a thumb button. It’s plain PLA, printed without supports, and the [[springs|@mechanisms#spring]] are printed too. Igor uses the second one. This is what the tries taught us:</p>
  {ol("<b>Print a ring first.</b> A thin slice of the case, just big enough for the deck to slide through, settles the fit before a two-hour print does. [[Gaps that work|@finishing#fit]].",
      "<b>Snug isn’t better.</b> The back cover wobbled, so its edges got tighter. Then it was hard to slide on, and it tore.",
      "<b>Let something stiff go in first.</b> A thin, springy strip can’t find a groove by itself. A stiff corner with a slope can.",
      "<b>Number every part.</b> Add an arrow for the direction, and mark which parts belong together. Old and new parts look alike on the table.",
      "<b>Draw a looser spare</b> of any part that has to click. If the first is too tight, the next try is ready.",
      "<b>Check the settings after opening the file.</b> Bambu Studio replaced some of the ones saved in ours, so the test wasn’t printed the way we thought.")}
  <figure class="shot"><img src="img/cover-edge.webp" width="1160" height="830" loading="lazy" alt="Two back covers side by side. On 5B a thin strip goes into the groove first, on 5C a stiff, sloped corner"><figcaption>The cover that tore, and its replacement. 5C isn’t printed yet, so the picture is a plan, not a result.</figcaption></figure>
  <h2 id="wishes">Want to print</h2>
  <p>A list, not a queue: we haven’t printed any of these yet. Times and weights are what the Bambu app says for Igor’s printer.</p>
  {sets(("Tiny Perry Platypus keychain", "29 minutes, 5 g. By Flexi JIMGA."),
        ("10 star fidget", "1.6 hours, 85 g. By BigDeX."),
        ("Spiral twist fidget, a cone", "1.8 hours, 34 g. By Nerdherderz."),
        ("[[Kick-Ass Trophy|mw-trophy]]", "2.2 hours, 54 g. By 3DPrintNovesia. It could say “Did It Anyways”."),
        ("Rootwoven Puppy", "5.7 hours, 101 g. By DElex3D."),
        ("Balloon Dog Poop Sculpture", "7.2 hours, 116 g. By Sculturissimo3D. It deserves a name plate for the artist."),
        ("[[A box that makes a card vanish|mw-vanish]]", "A magic prop. One version takes normal playing cards."),
        ("[[Tiny kettlebells|mw-bells]]", "Seven weights, for the desk."))}
  <h2 id="plastic">Which plastic for these?</h2>
  {ul("<b>Keychains, trophies and toys:</b> [[plain PLA|^basics.html]] is the easy start.",
      "<b>A balloon dog:</b> silk PLA, because it shines like a balloon.",
      "<b>Springs and clips:</b> plain PLA worked in the card case. It hasn’t been in use for long, so we don’t know yet how it ages.")}''',
    },
]

# drawing, name, what you see, causes and fixes (most likely first)
FAILS = [
    ("loose", "The corners lift, or it comes loose", "The base curls up, or the whole print slides around.",
     ["A greasy plate. [[Wash it|@first-layer#wash]].", "The wrong plate type in Bambu Studio, so the bed is [[too cool|quality]].",
      "Not enough touching the plate. [[Add a brim|@first-layer#brim]].", "A draft, or a big solid block. Close the door for ABS and ASA, keep [[windows and air conditioning off it|p-warp]], and use less infill."]),
    ("spaghetti", "Spaghetti", "A nest of loose string where the model should be.",
     ["The print came loose. Fix the sticking first.", "A part started in mid-air. [[Turn on support|@which-way-up#support]], and check the preview.",
      "The support itself fell over. Give it a [[brim, or make it denser|p-fail]].", "Next time, turn on spaghetti detection, so it [[stops sooner|detect]]."]),
    ("strings", "Hairs and strings", "Fine threads between parts, like a cobweb.",
     ["Damp filament. [[Dry it|^basics.html#drying]]. This is the cause to rule out first.", "The nozzle is [[too hot|p-string]]. Drop it by 5 °C at a time.",
      "The wrong filament preset. Pick the one that matches the spool.", "Some plastics just do it, PETG and TPU above all. A quick pass with a hair dryer removes the hairs."]),
    ("droop", "Droopy undersides", "Loops hang down under an arm, a chin or an arch.",
     ["It needed support, or [[a better angle|@which-way-up]].", "It was too fast or too warm to set in time. [[Slow down for overhangs|quality]].",
      "Not enough cooling. For PLA, check the fans are running, and open the door if the room is warm."]),
    ("under", "Gaps and missing lines", "Thin, holey walls, or a top you can see through.",
     ["A snagged or tangled spool. The printer [[tries to feel this and pause|tangle]].", "A part-blocked nozzle. Do a [[cold pull|@care#clogs]].",
      "Too cool, or too fast, for the plastic to [[melt in time|quality]].", "Damp filament.", "Only the top is thin? Add a top layer, or a little more infill under it."]),
    ("crack", "It splits between layers", "A crack runs around the print, or it snaps along a line.",
     ["The nozzle was [[too cool|p-crack]]. Go up 5 °C at a time.", "Too much fan or a cold draft, above all with ABS and ASA. Keep the door shut.",
      "Damp filament.", "It’s being pulled in its weak direction. [[Print it lying down|@which-way-up#turn]]."]),
    ("blob", "A lump around the nozzle", "Plastic wraps the whole hot end. It usually starts when a print [[comes loose and sticks to the nozzle|blob]].",
     ["Stop the print. <b>Don’t pull at it cold, and don’t press Home.</b>", "Lower the bed. For PLA, heat the nozzle to [[230 °C|blob]] and wait a minute.",
      "Wear heat-proof gloves. Ease the lump down and off with tweezers, away from the wires.", "Allow about 25 minutes, and follow [[Bambu’s steps|blob]] for the sock and nozzle. Then wash the plate, since that’s what started it."]),
    ("shift", "The layers jump sideways", "The top half is out of line with the bottom.",
     ["The nozzle hit something: a curled edge, a loose part, or support that came away.", "Something is [[blocking the rails|p-shift]], such as a scrap of filament.",
      "A loose belt. The P2S measures its belts and [[tells you|intro]] when they need tightening.", "Dirty, dry rods. [[Clean and oil them|@care#when]]."]),
    ("foot", "The bottom edge bulges", "The first few layers stick out like a foot.",
     ["Normal in small amounts. [[Sand it, or adjust it|@first-layer#foot]].", "The plate is too hot. Lower it by 5 °C.", "The nozzle is too low. Run the bed leveling."]),
    ("ghost", "Ripples beside edges", "Faint echoes next to letters and corners.",
     ["The printer is on a wobbly table. Move it to something heavy.", "It’s going too fast. Use Silent or Standard mode.", "A [[loose belt|p-ghost]]."]),
    ("seam", "A line of bumps up one side", "A scar in the same place on every layer.",
     ["That’s the seam, and every print has one. Set it to [[Back|seam]], and turn that side away.", "Round things show it most. Try the scarf seam setting, which [[slopes the join|seam]]."]),
]

# id, button, page, link text, answer
PICKS = [
    ("first", "Print something today", "file-to-print", "From a file to a finished print", "Ten steps, and the one look at the preview that saves many failed prints."),
    ("fix", "Fix a bad print", "when-it-goes-wrong", "When it goes wrong", "Eleven drawings. Find yours, and try the first cause first."),
    ("stick", "Make it stick, or get it off", "first-layer", "First layer", "Wash the plate with dish soap. Wait until it’s cool. That’s most of it."),
    ("figure", "Print a figure", "real-life", "In real life: two raccoons", "Start from a picture, ask for chunky parts, and give it a solid base."),
    ("strong", "Make it stronger", "strong-fast-pretty", "Strong, fast or pretty", "Add walls, not infill. And print it lying down."),
    ("turn", "Decide which way up", "which-way-up", "Which way up, and supports", "Biggest flat face down. Then see what still hangs in the air."),
    ("color", "Use several colors", "several-colors", "Several colors, and the waste", "Count the swaps, not the colors."),
    ("move", "Make something that moves", "mechanisms", "Mechanisms: parts that move", "Springs, magnets, gears, clips and hinges. Print the moving bit alone first."),
    ("part", "Make a part that fits", "finishing", "Gluing, sanding, painting, fitting", "Leave about 0.2 mm on each side, and test a thin slice first."),
    ("safe", "Look after it, safely", "care", "Care and safety", "Oil the rods, clear clogs, open a window, stay home while it prints."),
    ("know", "Learn what the parts are", "the-printer", "The P2S, part by part", "Three drawings and a word list, from AMS to warping."),
]
