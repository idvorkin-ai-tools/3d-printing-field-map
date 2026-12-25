"""Hand-drawn SVGs. Each viewBox is 360 wide so 13px text stays readable on a phone."""

import math


def fig(label: str, height: int, body: str, caption: str) -> str:
    svg = f'<svg class="dg" viewBox="0 0 360 {height}" role="img" aria-label="{label}">\n{body}\n</svg>'
    return f'<figure class="fig wide"><div class="media">{svg}</div><figcaption>{caption}</figcaption></figure>'


def t(x: float, y: float, s: str, cls: str = "t-mid", size: int = 13, anchor: str = "start") -> str:
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{s}</text>'


def layers(x: float, y: float, w: float, n: int, h: float = 9) -> str:
    return "".join(f'<rect x="{x}" y="{y + i * (h + 1)}" width="{w}" height="{h}" rx="{min(4, h / 2)}" class="lay{i % 2}"/>' for i in range(n))


def plate(x1: float, x2: float, y: float) -> str:
    return f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="4" rx="2" class="scale"/>'


def num(x: float, y: float, n: int) -> str:
    return f'<circle class="numb" cx="{x}" cy="{y}" r="10"/><text class="t-num" x="{x}" y="{y + 4.5}" font-size="13" text-anchor="middle">{n}</text>'


def printer() -> str:
    b = f'''{t(14, 20, "Front, with the door open", "t-ink", 14)}
<rect class="box" x="92" y="32" width="176" height="62" rx="10"/>
<circle class="spoolc" cx="118" cy="63" r="16"/><circle class="spoolc" cx="160" cy="63" r="16"/><circle class="spoolc" cx="200" cy="63" r="16"/><circle class="spoolc" cx="242" cy="63" r="16"/>
<circle class="hole" cx="118" cy="63" r="6"/><circle class="hole" cx="160" cy="63" r="6"/><circle class="hole" cx="200" cy="63" r="6"/><circle class="hole" cx="242" cy="63" r="6"/>
<rect class="box" x="78" y="98" width="204" height="196" rx="8"/><rect class="hole" x="92" y="112" width="176" height="168" rx="5"/>
<path class="ln" d="M92 146 H268"/><rect class="box-off" x="160" y="128" width="36" height="38" rx="5"/><path class="ah-off" d="M172 166 h12 l-6 10 z"/>
<path class="lay0" d="M164 224 q14 -34 28 0 z"/>
<rect class="box-def" x="110" y="224" width="140" height="7" rx="2"/><rect class="scale" x="104" y="231" width="152" height="9" rx="2"/>
<path class="ln dash" d="M116 240 V280 M244 240 V280"/>
{num(66, 63, 1)}<path class="ln" d="M76 63 H92"/>
{num(66, 146, 2)}<path class="ln" d="M76 146 H160"/>
{num(66, 212, 3)}<path class="ln" d="M76 212 L110 226"/>
{num(66, 258, 4)}<path class="ln" d="M76 258 L104 238"/>
{num(294, 200, 5)}<path class="ln" d="M284 200 H268"/>
{t(14, 324, "1  AMS: feeds the spools", "t-mid")}{t(14, 344, "2  Toolhead: melts and places plastic", "t-mid")}{t(14, 364, "3  Build plate: lifts out, flexes", "t-mid")}
{t(14, 384, "4  Heatbed: warms the plate, moves down", "t-mid")}{t(14, 404, "5  Side fan unit: cool air in, or warm air round", "t-mid")}'''
    return fig("The printer from the front. The AMS with four spools sits on top. Inside, the toolhead slides on a rail above a model. The model stands on a build plate, which lies on the heatbed. A fan unit is on the right wall.",
               416, b, "A simple sketch, not to scale. The bed moves down as the print grows.")


def back() -> str:
    b = f'''{t(14, 20, "The back", "t-ink", 14)}
<rect class="box" x="60" y="34" width="150" height="190" rx="8"/>
<rect class="box-def" x="76" y="50" width="54" height="26" rx="4"/><path class="ln-off" d="M103 50 C103 30 150 26 160 34"/>
<rect class="box-off" x="164" y="150" width="34" height="42" rx="4"/>
<path class="lay0" d="M176 204 q8 -8 14 2 q8 6 -2 12 q-12 6 -16 -4 z"/><path class="lay1" d="M184 226 q10 -8 16 3 q2 10 -10 9 q-12 -2 -6 -12 z"/>
<path class="ln" d="M160 246 h50 v26 h-50 z"/>
<circle class="spoolc" cx="38" cy="104" r="22"/><circle class="hole" cx="38" cy="104" r="8"/>
<path class="ln" d="M130 63 H222"/>{t(226, 60, "Buffer: takes up", "t-def")}{t(226, 76, "slack, feels snags", "t-def")}
<path class="ln" d="M198 171 H222"/>{t(226, 168, "Chute: waste", "t-off")}{t(226, 184, "drops out here", "t-off")}
<path class="ln" d="M210 260 H222"/>{t(226, 264, "Your bin")}
{t(8, 146, "Spool")}{t(8, 162, "holder")}'''
    return fig("The printer from behind. A buffer box takes the filament tube. A chute drops small blobs of waste into a bin. A spool holder hangs on the side.",
               284, b, "Put a bin under the chute, and never cover the chute itself. Positions are approximate.")


def toolhead() -> str:
    b = f'''<path class="fil" d="M130 6 V206"/>
<circle class="box-off" cx="112" cy="52" r="14"/><circle class="box-off" cx="148" cy="52" r="14"/>
<path class="ln-crit" d="M92 92 H168"/><path class="ah-crit" d="M92 86 l16 6 l-16 6 z"/>
<g class="ln"><path d="M104 118 h52 M104 126 h52 M104 134 h52 M104 142 h52"/></g>
<rect class="box-crit" x="100" y="158" width="60" height="34" rx="4"/>
<path class="sock" d="M94 172 h72 v26 l-22 12 h-28 l-22 -12 z"/>
<path class="brass" d="M118 206 h24 l-8 16 h-8 z"/>
<path class="lay0" d="M40 224 h92 v8 h-92 z"/><path class="lay1" d="M40 233 h180 v8 h-180 z"/>{plate(28, 236, 243)}
<path class="ln" d="M164 52 H196"/>{t(200, 48, "Extruder gears", "t-off")}{t(200, 64, "grip and push")}
<path class="ln" d="M170 92 H196"/>{t(200, 96, "Cutter snips it", "t-crit")}
<path class="ln" d="M158 130 H196"/>{t(200, 134, "Cold part, with a fan")}
<path class="ln" d="M162 168 H196"/>{t(200, 172, "Heater: up to 300 °C", "t-crit")}
<path class="ln" d="M166 196 H196"/>{t(200, 200, "Silicone sock")}
<path class="ln" d="M138 214 L196 222"/>{t(200, 226, "Nozzle: 0.4 mm hole", "t-ink")}'''
    return fig("Inside the toolhead, top to bottom: filament goes between two gears, past a cutter, through a cold part with fins, into a heater wrapped in a silicone sock, and out of the nozzle as a line on the layer below.",
               256, b, "Everything between the spool and the plate. Most feeding problems live in this picture.")


def route() -> str:
    steps = [("A file", "STL, 3MF"), ("Slicer", "cuts layers"), ("Printer", "lays them"), ("Plate", "cool, flex")]
    b = ""
    for i, (a, c) in enumerate(steps):
        x = 8 + i * 89
        b += f'<rect class="{"box-off" if i == 1 else "box"}" x="{x}" y="86" width="76" height="52" rx="9"/>{t(x + 38, 108, a, "t-ink", 14, "middle")}{t(x + 38, 127, c, "t-mid", 13, "middle")}'
        if i < 3:
            b += f'<path class="ah" d="M{x + 78} 107 l8 5 l-8 5 z"/>'
    b += '<path class="ln" d="M28 66 l18 -34 l18 34 z M46 32 v34 M37 49 h18"/>' + layers(117, 30, 36, 7, 4)
    b += '<rect class="hole" x="203" y="26" width="42" height="42" rx="4"/><path class="ah-off" d="M218 34 h12 l-6 10 z"/>' + layers(212, 46, 24, 3, 4) + plate(207, 241, 62)
    b += '<path class="ln-def" d="M284 64 q28 14 56 -4"/>' + '<path class="lay0" d="M302 50 l10 -24 l10 24 z"/>'
    return fig("Four steps in a row: a file, the slicer that cuts it into layers, the printer that lays the layers down, and the plate you flex to free the print.", 150, b,
               "The slicer step is where you win or lose. The printer only does what the slicer told it.")


def preview() -> str:
    b = f'''<rect class="hole" x="8" y="8" width="344" height="232" rx="8"/>
<rect class="box" x="18" y="18" width="112" height="112" rx="6"/>
<rect class="lay0" x="26" y="30" width="11" height="11"/>{t(43, 40, "Outer wall")}<rect class="lay1" x="26" y="50" width="11" height="11"/>{t(43, 60, "Infill")}
<rect class="supc" x="26" y="70" width="11" height="11"/>{t(43, 80, "Support")}<rect class="towerc" x="26" y="90" width="11" height="11"/>{t(43, 100, "Prime tower")}{t(26, 120, "Total 2h 10m", "t-ink")}
{plate(140, 320, 210)}{layers(182, 100, 44, 11)}
<rect class="lay0" x="252" y="120" width="34" height="9" rx="4"/><rect class="lay1" x="252" y="110" width="34" height="9" rx="4"/>
<rect class="crit-ring" x="246" y="104" width="46" height="31" rx="8"/>{t(269, 96, "nothing below", "t-crit", 13, "middle")}
<g class="supc"><rect x="150" y="150" width="4" height="60"/><rect x="159" y="150" width="4" height="60"/><rect x="168" y="150" width="4" height="60"/></g><rect class="lay1" x="146" y="140" width="40" height="9" rx="4"/>
<rect class="scale" x="334" y="22" width="5" height="190" rx="2"/><circle class="doto" cx="336.5" cy="86" r="8"/>
<rect class="scale" x="140" y="226" width="180" height="5" rx="2"/><circle class="dotd" cx="236" cy="228.5" r="8"/>
{t(352, 262, "Right slider: which layer", "t-off", 13, "end")}{t(8, 262, "Bottom: path", "t-def")}
{t(8, 284, "Drag the right one from the bottom to the top.", "t-ink")}'''
    return fig("A drawing of the slicer preview. A colored list on the left shows walls, infill, support and prime tower with the total time. A slider on the right picks the layer. A slider at the bottom follows the path. One floating piece has nothing under it and is ringed in red.",
               294, b, "What to look for: pieces that start in mid-air, like the ringed one. Without support it will print as loose string.")


def angle() -> str:
    b = f'''<path class="ln" d="M30 210 H330"/>{t(334, 206, "flat", "t-dim", 13, "end")}
<path class="wedge-crit" d="M50 210 L250 210 A200 200 0 0 0 223 110 z"/><path class="wedge-mid" d="M50 210 L223 110 A200 200 0 0 0 191 69 z"/><path class="wedge-ok" d="M50 210 L191 69 A200 200 0 0 0 50 10 z"/>
<path class="ln-crit" d="M50 210 L232 105"/><path class="ln-off" d="M50 210 L198 62"/><path class="ln" d="M50 210 V10"/>
{t(60, 34, "upright", "t-dim")}{t(74, 98, "prints", "t-ok")}{t(74, 114, "cleanly", "t-ok")}
{t(238, 104, "30°: Bambu’s", "t-crit")}{t(238, 120, "line for support", "t-crit")}{t(204, 58, "45°: the old", "t-off")}{t(204, 74, "safe rule", "t-off")}
{t(150, 196, "needs support", "t-crit")}'''
    return fig("A quarter circle of slopes measured up from flat. Below 30 degrees needs support. From 30 to 45 degrees is a gray area. Steeper than 45 degrees prints cleanly.",
               224, b, "Angles here are measured up from flat, the way Bambu Studio does it. Some guides measure from upright, which flips the numbers.")


def letters() -> str:
    b = f'''{plate(14, 346, 144)}
<path class="lay0" d="M48 144 V64 H18 V44 H98 V64 H68 V144 z"/>
<path class="ln-crit" d="M20 68 q8 14 14 2 M78 68 q8 16 16 2"/>
<path class="lay0" d="M170 144 V104 L138 48 H160 L180 84 L200 48 H222 L190 104 V144 z"/>
<path class="lay0" d="M262 144 V44 H282 V82 H320 V44 H340 V144 H320 V102 H282 V144 z"/>
{t(58, 30, "T", "t-ink", 18, "middle")}{t(180, 30, "Y", "t-ink", 18, "middle")}{t(301, 30, "H", "t-ink", 18, "middle")}
{t(58, 168, "arms droop", "t-crit", 13, "middle")}{t(180, 168, "slopes out", "t-ok", 13, "middle")}{t(301, 168, "makes a bridge", "t-ok", 13, "middle")}
{t(58, 186, "support, or flip", "t-mid", 13, "middle")}{t(180, 186, "no support", "t-mid", 13, "middle")}{t(301, 186, "often no support", "t-mid", 13, "middle")}'''
    return fig("Three letters standing on the plate. The arms of the T stick straight out and droop. The arms of the Y slope outward and print fine. The bar of the H is held at both ends and prints as a bridge.",
               198, b, "Ask which letter your model looks like. Upside down, a T has no problem at all.")


def orient() -> str:
    lying = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="9" rx="4" class="lay{i % 2}"/>' for i, (x, y, w) in enumerate([(212, 92, 122), (212, 102, 122), (212, 112, 122)]))
    b = f'''{t(14, 20, "Standing up", "t-ink", 14)}{t(204, 20, "Lying down", "t-ink", 14)}
{layers(56, 34, 26, 9)}{plate(20, 150, 125)}<path class="ln-crit" d="M50 83 l8 4 l8 -6 l8 6 l12 -4"/>{t(92, 88, "splits here", "t-crit")}
{lying}{plate(204, 344, 123)}{t(212, 80, "lines run through", "t-ok")}
{t(14, 150, "Pulled apart at 31 MPa")}{t(204, 150, "Pulled apart at 63 MPa")}{t(14, 170, "Tilted 45°: 40 MPa", "t-off")}'''
    return fig("A bar printed standing up splits between two layers. The same bar printed lying down has lines running through its whole length and holds twice as much.",
               182, b, 'Same plastic, same printer, half the strength. PLA test bars from <a href="https://www.cnckitchen.com/blog/stop-printing-flat-the-45-secret-for-stronger-parts" target="_blank" rel="noopener">CNC Kitchen</a>. MPa is force per area; more is stronger.')


def support() -> str:
    b = f'''<rect class="lay0" x="60" y="34" width="190" height="34" rx="5"/><rect class="lay0" x="60" y="60" width="40" height="112"/>
<rect class="iface" x="122" y="76" width="128" height="4" rx="2"/><rect class="iface" x="122" y="82" width="128" height="4" rx="2"/><rect class="iface" x="122" y="88" width="128" height="4" rx="2"/>
<g class="supc"><rect x="126" y="94" width="5" height="78"/><rect x="146" y="94" width="5" height="78"/><rect x="166" y="94" width="5" height="78"/><rect x="186" y="94" width="5" height="78"/><rect x="206" y="94" width="5" height="78"/><rect x="226" y="94" width="5" height="78"/><rect x="243" y="94" width="5" height="78"/></g>
{plate(40, 270, 172)}
<path class="ln" d="M252 72 H268"/>{t(272, 70, "Gap: about", "t-ink")}{t(272, 86, "one layer", "t-ink")}
<path class="ln" d="M252 92 L268 106"/>{t(272, 112, "Interface:", "t-def")}{t(272, 128, "solid roof", "t-def")}
{t(272, 154, "Base: thin,")}{t(272, 170, "easy to snap")}{t(68, 55, "your model", "t-num")}'''
    return fig("Support under an overhang. Thin upright walls carry a nearly solid roof called the interface. A small gap separates the roof from the model.",
               188, b, "Bigger gap: support comes off easily, rougher underside. Smaller gap: smoother, harder to remove.")


def treenormal() -> str:
    b = f'''{t(14, 20, "Tree", "t-ink", 14)}{t(200, 20, "Normal", "t-ink", 14)}
<path class="lay0" d="M20 160 V60 q0 -24 26 -24 h70 v14 h-60 q-12 0 -12 14 V160 z"/>
<path class="tree" d="M112 160 Q112 120 92 92 Q86 78 80 56 M110 130 Q110 90 106 56 M100 104 Q96 80 94 56"/>
<rect class="lay0" x="206" y="36" width="140" height="16" rx="3"/><rect class="lay0" x="206" y="36" width="20" height="124"/>
<g class="supc"><rect x="238" y="60" width="5" height="100"/><rect x="254" y="60" width="5" height="100"/><rect x="270" y="60" width="5" height="100"/><rect x="286" y="60" width="5" height="100"/><rect x="302" y="60" width="5" height="100"/><rect x="318" y="60" width="5" height="100"/><rect x="334" y="60" width="5" height="100"/></g><rect class="iface" x="236" y="55" width="106" height="4" rx="2"/>
{plate(12, 150, 160)}{plate(198, 350, 160)}{t(14, 184, "Figures, odd shapes", "t-ok")}{t(200, 184, "Wide flat undersides", "t-ok")}'''
    return fig("Left: tree support, branches that grow around the model and touch it at the tips. Right: normal support, straight walls under a wide flat underside.",
               196, b, "Bambu Studio’s default is tree. Its Tree Hybrid style puts normal support under big flat areas.")


def cutaway() -> str:
    waves = "".join(f'<path class="infl" d="M{62 + i * 22} 74 q12 18 0 36 q-12 18 0 36"/>' for i in range(6))
    b = f'''<rect class="lay0" x="40" y="44" width="160" height="126" rx="6"/><rect class="lay1" x="46" y="50" width="148" height="114" rx="4"/><rect class="hole" x="52" y="66" width="136" height="86"/>{waves}
<path class="ln" d="M120 44 L216 34"/>{t(220, 32, "Top layers: 5", "t-ink")}
<path class="ln" d="M194 84 H216"/>{t(220, 80, "Walls: 2", "t-off")}{t(220, 96, "most of the strength", "t-off")}
<path class="ln" d="M176 124 H216"/>{t(220, 122, "Infill: 15%", "t-def")}{t(220, 138, "a light filling", "t-def")}
<path class="ln" d="M160 160 L216 168"/>{t(220, 172, "Bottom layers: 3", "t-ink")}'''
    return fig("A print cut open. Two walls form the skin, solid layers close the top and bottom, and a light wavy infill fills the middle.",
               186, b, "The numbers are Bambu Studio’s own 0.20 mm Standard preset for the P2S.")


def dome() -> str:
    def stack(cx: int, h: float) -> str:
        out, y, i = "", 116.0, 0
        while y > 34:
            r = max(0.0, 1 - ((116 - y + h / 2) / 82) ** 2) ** 0.5 * 48
            if r > 2:
                out += f'<rect x="{cx - r:.1f}" y="{y - h:.1f}" width="{2 * r:.1f}" height="{h - 0.6:.1f}" class="lay{i % 2}"/>'
            y -= h
            i += 1
        return out
    b = stack(62, 4.1) + stack(180, 10.25) + stack(298, 14.4) + plate(8, 352, 117)
    for x, a, c, d in ((62, "0.08 mm", "1 h 19 min", "faces, curves"), (180, "0.20 mm", "36 min", "nearly all"), (298, "0.28 mm", "28 min", "rough, quick")):
        b += t(x, 142, a, "t-ink", 14, "middle") + t(x, 161, c, "t-off", 13, "middle") + t(x, 179, d, "t-mid", 13, "middle")
    return fig("Three domes made of layers. Thin layers make a smooth dome, medium layers show small steps, thick layers show big steps.",
               190, b, 'Times are for the same small ghost, from <a href="https://wiki.bambulab.com/en/software/bambu-studio/layer-height" target="_blank" rel="noopener">Bambu’s wiki</a>. Steps are drawn larger than life.')


def squish() -> str:
    def row(x: int, rx: float, ry: float, step: float, y: float) -> str:
        return "".join(f'<ellipse cx="{x + i * step}" cy="{y}" rx="{rx}" ry="{ry}" class="lay{i % 2}"/>' for i in range(5))
    b = f'''{row(22, 8, 8, 20, 76)}{plate(8, 112, 88)}{row(144, 11, 6.5, 18, 81)}{plate(128, 232, 88)}{row(264, 13, 3.5, 18, 84)}<path class="ln-crit" d="M273 80 v-9 M291 80 v-9 M309 80 v-9 M327 80 v-9"/>{plate(248, 352, 88)}
{t(60, 40, "Too high", "t-crit", 14, "middle")}{t(180, 40, "Right", "t-ok", 14, "middle")}{t(300, 40, "Too low", "t-crit", 14, "middle")}
{t(60, 112, "gaps between", "t-mid", 13, "middle")}{t(60, 128, "round lines", "t-mid", 13, "middle")}{t(180, 112, "flat lines", "t-mid", 13, "middle")}{t(180, 128, "that touch", "t-mid", 13, "middle")}{t(300, 112, "rough ridges,", "t-mid", 13, "middle")}{t(300, 128, "thin spots", "t-mid", 13, "middle")}'''
    return fig("First-layer lines seen from the end. Too high: round lines with gaps. Right: slightly flattened lines that touch. Too low: smeared lines with ridges pushed up between them.",
               140, b, "The first layer should look like one sheet, not like separate strings.")


def water() -> str:
    b = f'''<rect class="box" x="16" y="34" width="150" height="88" rx="8"/><rect class="box" x="194" y="34" width="150" height="88" rx="8"/>
<g class="drop"><circle cx="42" cy="58" r="8"/><circle cx="78" cy="80" r="11"/><circle cx="118" cy="56" r="9"/><circle cx="140" cy="94" r="8"/><circle cx="52" cy="102" r="7"/><circle cx="102" cy="106" r="6"/></g>
<path class="drop" d="M200 44 q40 -8 70 0 t68 0 V112 q-30 8 -68 2 t-70 0 z"/>
{t(91, 24, "Beads up: greasy", "t-crit", 14, "middle")}{t(269, 24, "Even film: clean", "t-ok", 14, "middle")}{t(91, 144, "wash it again", "t-mid", 13, "middle")}{t(269, 144, "dry it, hold the edges", "t-mid", 13, "middle")}'''
    return fig("Two rinsed plates. On the left the water forms beads, so the plate is greasy. On the right it spreads in one even film, so the plate is clean.",
               156, b, "The water test takes five seconds and settles most arguments about sticking.")


SMALL = {
    "spaghetti": ("Loose loops of filament heaped where the model should be.",
                  plate(14, 146, 92) + '<path class="str" d="M40 88 q-14 -30 16 -34 q30 -2 18 22 q-10 16 -24 2 q-12 -20 20 -32 q34 -8 36 20 q0 24 -26 18 q-24 -8 -6 -30 q20 -20 40 2 q12 20 -8 30 q-30 8 -46 -4"/>'),
    "loose": ("A block whose corners curl up off the plate.",
              plate(14, 146, 92) + '<path class="lay0" d="M30 34 H130 L134 80 Q104 92 80 92 Q56 92 26 80 z"/><path class="ln-crit" d="M26 90 V84 M134 90 V84"/><path class="ah-crit" d="M22 85 l4 -8 l4 8 z M130 85 l4 -8 l4 8 z"/>'),
    "strings": ("Two posts with thin hairs stretched between them.",
                plate(14, 146, 92) + layers(30, 32, 22, 6) + layers(108, 32, 22, 6) + '<path class="hair" d="M52 42 q28 10 56 0 M52 56 q28 14 56 -2 M52 66 q28 6 56 2 M52 80 q28 12 56 -3"/>'),
    "under": ("A block with missing lines and gaps in its side.",
              plate(14, 146, 92) + "".join(f'<path class="thin{i % 2}" d="M36 {38 + i * 10} H{70 + (i * 17) % 40} M{80 + (i * 17) % 40} {38 + i * 10} H124"/>' for i in range(6))),
    "shift": ("A tower whose upper half has jumped sideways.",
              plate(14, 146, 92) + layers(44, 62, 44, 3) + layers(68, 32, 44, 3) + '<path class="ln-crit" d="M92 72 H112"/><path class="ah-crit" d="M120 72 l-9 -5 v10 z"/>'),
    "crack": ("A tall block with a crack running between two layers.",
              plate(14, 146, 92) + layers(50, 32, 60, 6) + '<path class="gap" d="M48 62 q16 -7 34 -1 t30 -2 l0 4 q-16 7 -32 2 t-32 1 z"/>'),
    "droop": ("An arm sticking out with strings sagging below it.",
              plate(14, 146, 92) + layers(34, 32, 30, 6) + '<rect class="lay0" x="34" y="32" width="96" height="9" rx="4"/><rect class="lay1" x="34" y="42" width="92" height="9" rx="4"/><path class="str" d="M70 52 q8 22 16 2 q8 26 16 0 q8 18 16 -2"/>'),
    "blob": ("A nozzle wrapped in a big lump of melted plastic.",
             '<rect class="box" x="58" y="10" width="44" height="26" rx="4"/><path class="lay0" d="M50 32 q-20 12 -6 32 q10 18 36 18 q30 0 38 -20 q8 -22 -10 -30 z"/><path class="brass" d="M70 70 h20 l-7 18 h-6 z"/>' + plate(14, 146, 96)),
    "foot": ("A block whose bottom edge bulges outward.",
             plate(14, 146, 92) + layers(50, 32, 60, 4) + '<rect class="lay0" x="47" y="72" width="66" height="9" rx="4"/><rect class="lay1" x="38" y="82" width="84" height="9" rx="4"/><path class="ln-crit" d="M22 87 h10 M128 87 h10"/>'),
    "ghost": ("Faint ripples on a wall beside a sharp letter shape.",
              '<rect class="lay1" x="24" y="20" width="112" height="76" rx="4"/><path class="lay0" d="M40 32 h12 v52 h-12 z"/><path class="rip" d="M60 32 v52 M69 32 v52 M78 32 v52 M87 32 v52 M96 32 v52"/>'),
    "seam": ("A round post with a line of small bumps up one side.",
             plate(14, 146, 92) + layers(50, 32, 60, 6) + '<g class="seamdot">' + "".join(f'<circle cx="80" cy="{36 + i * 10}" r="3.4"/>' for i in range(6)) + "</g>"),
}


def small(name: str) -> str:
    label, body = SMALL[name]
    return f'<svg class="dg mini" viewBox="0 0 160 104" role="img" aria-label="{label}">{body}</svg>'


def swaps() -> str:
    c = ["cA", "cB", "cC"]
    stand = "".join(f'<rect class="{c[k]}" x="{30 + k * 22}" y="{34 + i * 10}" width="22" height="9"/>' for i in range(10) for k in range(3))
    stack = "".join(f'<rect class="{c[(i // 2)]}" x="208" y="{74 + (5 - i) * 10}" width="110" height="9" rx="3"/>' for i in range(6))
    b = f'''{t(14, 20, "Colors side by side", "t-ink", 14)}{t(200, 20, "Colors stacked", "t-ink", 14)}{stand}{stack}{plate(14, 156, 134)}{plate(196, 340, 134)}
{t(104, 74, "every layer", "t-crit")}{t(104, 90, "swaps twice", "t-crit")}{t(208, 62, "one swap per band", "t-ok")}
{t(14, 160, "10 layers: 20 swaps", "t-crit")}{t(200, 160, "6 layers: 2 swaps", "t-ok")}'''
    return fig("Left: a tower with three colors side by side, so every layer needs two color swaps. Right: a flat piece with the colors stacked in bands, so it needs only two swaps in all.",
               172, b, "Each swap throws plastic away. Count swaps, not colors.")


def wastebars() -> str:
    rows = [("0.20 mm layers", 83, "153 swaps"), ("0.28 mm layers", 61, "111 swaps")]
    b = t(8, 20, "Plastic wasted by one four-color cube", "t-ink", 14)
    for i, (a, g, c) in enumerate(rows):
        y = 34 + i * 52
        b += t(8, y + 12, f"{a}, {c}") + f'<rect class="lay0" x="8" y="{y + 19}" width="{g * 3.2:.0f}" height="16" rx="4"/>' + t(16 + g * 3.2, y + 32, f"{g} g", "t-off", 14)
    return fig("Bar chart. At 0.20 millimeter layers the cube wastes 83 grams with 153 swaps. At 0.28 millimeter layers it wastes 61 grams with 111 swaps.",
               142, b, 'Measured by <a href="https://wiki.bambulab.com/en/software/bambu-studio/reduce-wasting-during-filament-change" target="_blank" rel="noopener">Bambu</a>. Fewer layers, fewer swaps, less waste.')


def mesh() -> str:
    import math
    pts = [(80 + 46 * math.cos(math.tau * i / 9), 84 + 46 * math.sin(math.tau * i / 9)) for i in range(9)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    spokes = "".join(f"M80 84 L{x:.1f} {y:.1f} " for x, y in pts)
    b = f'''{t(80, 22, "STL: triangles", "t-ink", 14, "middle")}{t(262, 22, "STEP: real curves", "t-ink", 14, "middle")}
<polygon class="box-off" points="{poly}"/><path class="ln-off" d="{spokes}"/><circle class="box-def" cx="262" cy="84" r="46"/><path class="ln-def" d="M262 84 H308"/>{t(272, 78, "r = 20", "t-def")}
{t(80, 154, "print it", "t-mid", 13, "middle")}{t(262, 154, "change it, then print", "t-mid", 13, "middle")}'''
    return fig("Left: a circle in an STL file is a ring of flat triangles. Right: a circle in a STEP file is a true circle with a radius you can change.",
               166, b, "A 3MF holds triangles too, plus colors and settings. Real files use far more triangles than this.")


def fit() -> str:
    def peg(x: int, gap: int, a: str, c: str, cls: str) -> str:
        return (f'<path class="scale" d="M{x} 48 h{34 - gap} v44 h{16 + 2 * gap} v-44 h{34 - gap} v58 h-84 z"/><rect class="lay0" x="{x + 34}" y="30" width="16" height="60" rx="2"/>'
                f'{t(x + 42, 126, a, cls, 13, "middle")}{t(x + 42, 143, c, "t-mid", 13, "middle")}')
    b = f'''{t(8, 18, "Gap on each side, enlarged", "t-ink", 14)}{peg(8, 2, "0.15–0.20 mm", "snug, stays put", "t-off")}{peg(138, 5, "0.20–0.25 mm", "slides", "t-ok")}{peg(268, 9, "0.30–0.40 mm", "loose, drops in", "t-def")}'''
    return fig("Three pegs in three holes. A gap of 0.15 to 0.20 millimeters is snug. 0.20 to 0.25 slides. 0.30 to 0.40 is loose.",
               154, b, 'Starting points from the <a href="https://makerspace.uflib.ufl.edu/services/3dprocess/recommended-software-for-3d-printing/designing-for-3d-printing-tolerances-on-the-mk4-and-xl/" target="_blank" rel="noopener">University of Florida makerspace</a>, measured on Prusa printers, not a P2S.')


def coldpull() -> str:
    def noz(x: int) -> str:
        return f'<path class="box" d="M{x} 40 h50 v50 l-17 22 h-16 l-17 -22 z"/><path class="hole" d="M{x + 18} 40 h14 v52 l-4 20 h-6 l-4 -20 z"/>'
    b = f'''{noz(30)}{noz(155)}{noz(280)}
<path class="lay0" d="M50 14 h10 v80 l-3 18 h-4 l-3 -18 z"/><circle class="germ" cx="55" cy="100" r="2.4"/><circle class="germ" cx="53" cy="88" r="2.4"/>
<path class="lay1" d="M175 14 h10 v80 l-3 18 h-4 l-3 -18 z"/><circle class="germ" cx="180" cy="100" r="2.4"/><circle class="germ" cx="178" cy="88" r="2.4"/>
<path class="lay1" d="M300 -4 h10 v34 l-3 14 h-4 l-3 -14 z"/><circle class="germ" cx="305" cy="34" r="2.4"/><circle class="germ" cx="304" cy="22" r="2.4"/><path class="ln-ok" d="M330 40 V18"/><path class="ah-ok" d="M330 10 l-5 10 h10 z"/>
{t(55, 134, "1  Hot", "t-crit", 14, "middle")}{t(180, 134, "2  Cooler", "t-def", 14, "middle")}{t(305, 134, "3  Pull", "t-ok", 14, "middle")}
{t(55, 152, "fresh PLA in", "t-mid", 13, "middle")}{t(180, 152, "it grips the dirt", "t-mid", 13, "middle")}{t(305, 152, "dirt comes out", "t-mid", 13, "middle")}'''
    return fig("A cold pull in three steps. Fresh filament melts into the nozzle, cools until it grips the specks of dirt, and is pulled out with the dirt stuck to its tip.",
               164, b, "A cold pull cleans the inside of the nozzle with a piece of filament.")


def oil() -> str:
    b = f'''<path class="rod" d="M30 44 H330 M30 60 H330"/><g class="drop"><circle cx="90" cy="52" r="5"/><circle cx="180" cy="52" r="5"/><circle cx="270" cy="52" r="5"/></g>
{t(30, 28, "Smooth rods: a few drops of oil", "t-def", 14)}{t(30, 86, "never grease on these")}
<path class="rod" d="M30 136 H330"/><path class="screw" d="{"".join(f"M{34 + i * 12} 128 l7 16 " for i in range(25))}"/>
{t(30, 118, "Threaded screws: a thin coat of grease", "t-off", 14)}{t(30, 166, "the three that lift the bed")}'''
    return fig("Two kinds of metal bars. Smooth rods get a few drops of oil. Threaded lead screws get grease.", 178, b, "Oil and grease both come in the box. Mixing them up is the easy mistake.")


def rack(x: float, cy: float, side: int, n: int = 7) -> str:
    """Vertical toothed bar. Its teeth point to `side` (-1 left, 1 right) and leave a gap at cy."""
    p = 40 * math.pi / 12
    teeth = "".join(f'<path d="M{x} {cy + (k + .5) * p - 4:.1f} l{side * 8} 2 v4 l{-side * 8} 2 z"/>' for k in range(-(n // 2) - 1, n // 2 + 1))
    top = cy - (n // 2 + 1) * p
    return f'<rect x="{x if side < 0 else x - 10}" y="{top:.1f}" width="10" height="{(n + 1) * p:.1f}"/>{teeth}'


def gear(cx: float, cy: float) -> str:
    teeth = "".join(f'<path d="M15 -4 l8 2 v4 l-8 2 z" transform="rotate({i * 30})"/>' for i in range(12))
    return f'<g transform="translate({cx} {cy})"><g id="m-gear" class="lay0">{teeth}<circle r="16.5"/><circle class="hole" r="5"/><circle class="hole" cx="10" r="2.2"/></g></g>'


def act(name: str, label: str, svg: str) -> str:
    """A drawing with a button under it. mechanisms.js shows the button and moves the parts."""
    return svg.replace("</svg></div>", f'</svg><button class="act" type="button" id="{name}" hidden>{label}</button></div>')


def bow() -> str:
    b = f'''<rect class="box" x="20" y="30" width="16" height="190" rx="3"/>{t(20, 20, "Case wall")}
<rect class="scale" x="222" y="30" width="4" height="190" rx="2"/>
<g id="m-slide"><rect class="box-off" x="180" y="56" width="42" height="40" rx="6"/>{t(201, 81, "Slider", "t-off", 13, "middle")}</g>
<path id="m-bow" class="bow" d="M36 125 Q104 175 180 76"/><circle class="lay0" cx="36" cy="125" r="6"/><circle id="m-ball" class="lay0" cx="180" cy="76" r="6"/>
<path class="ln-dash" d="M174 125 H236"/>{t(240, 80, "Stays here", "t-ok")}{t(240, 122, "The middle:", "t-off")}{t(240, 138, "hardest push", "t-off")}{t(240, 178, "or here", "t-ok")}
{t(60, 212, "Curved strip")}'''
    return act("m-snap", "Slide it", fig("A curved strip of plastic between a fixed wall on the left and a slider on the right. The slider rests at the top or at the bottom. In the middle the strip is squeezed the most.",
               232, b, "One strip, seen from above. The case has two, one on each side of the slider."))


def pen() -> str:
    b = f'''<rect class="box" x="96" y="60" width="128" height="164" rx="8"/>
<g id="m-down"><path class="lay1" d="M190 100 V30 H150 V20 H210 V34 H200 V100 z"/><g class="lay1">{rack(190, 140, -1)}</g><path class="lay1" d="M190 180 h10 v36 l-20 20 v36 h-6 v-42 l16 -16 z M140 230 h6 v42 h-6 z M140 230 h40 v5 h-40 z"/></g>
<g id="m-up"><g class="post">{rack(130, 140, 1)}</g><path class="post" d="M120 180 h10 v28 l33 14 v36 h-6 v-32 l-37 -16 z"/><rect class="mag" x="153" y="256" width="14" height="6"/></g>
{gear(160, 140)}
<rect class="mag" x="206" y="66" width="14" height="8"/><g id="m-top"><rect class="mag" x="206" y="38" width="14" height="8"/><rect class="lay1" x="204" y="28" width="18" height="10"/></g>
<path class="supc" d="M70 296 h82 v12 h16 v-12 h82 v30 h-180 z"/><rect id="m-new" class="newmag" x="153" y="263" width="14" height="8"/>
{t(244, 34, "Button", "t-off")}{t(236, 56, "These two", "t-crit")}{t(236, 72, "push apart", "t-crit")}{t(236, 144, "Gear", "t-off")}<path class="ln" d="M232 140 H184"/>
{t(8, 144, "backs away", "t-def")}{t(8, 128, "Holder:", "t-def")}{t(236, 262, "Tube: presses", "t-off")}{t(236, 278, "it in", "t-off")}{t(8, 270, "New magnet", "t-ok")}{t(8, 316, "Your print", "t-dim")}'''
    return act("m-press", "Press and hold", fig("A pen cut open. The button pushes a toothed bar down. A gear in the middle turns and lifts a second toothed bar. A tube on the first bar presses a small magnet into a hole, while the holding magnet on the second bar moves up and away.",
               332, b, "A simple sketch of Bart Visser’s pen, not to scale."))


def clip() -> str:
    b = f'''<path class="lay0" d="M20 40 h40 q0 0 8 0 l120 8 v-10 l34 14 v10 h-126 q-30 2 -36 22 v44 h-40 z"/>
<path class="box" d="M214 20 h40 v18 h-40 z M214 74 h40 v52 h-40 z"/>
<circle class="crit-ring" cx="70" cy="72" r="13" fill="none"/><path class="ln-crit" d="M80 84 L100 108"/>{t(104, 112, "Round this", "t-crit")}{t(104, 128, "corner", "t-crit")}
{t(76, 32, "Thicker at the root", "t-off")}{t(262, 48, "Slope: slides", "t-ok")}{t(262, 64, "in by itself", "t-ok")}{t(262, 100, "The other part")}'''
    return fig("A clip from the side. A springy arm, thicker at its root, ends in a hook with a sloped front that catches behind the edge of another part. The inside corner at the root is ringed.", 138, b, "The arm bends down as the hook goes through, then springs back up.")


def hinge() -> str:
    b = f'''<circle class="lay1" cx="90" cy="70" r="46"/><circle class="hole" cx="90" cy="70" r="28"/><circle class="lay0" cx="90" cy="70" r="21"/><rect class="lay1" x="122" y="96" width="76" height="20"/>{plate(20, 210, 116)}
<path class="ln-off" d="M90 45.5 L150 24"/>{t(154, 24, "The gap: 0.2 to 0.3 mm", "t-off")}<path class="ln" d="M104 62 L160 54"/>{t(164, 58, "Pin, lying flat")}
{t(214, 122, "Build plate", "t-dim")}'''
    return fig("A hinge seen from the end. A round pin sits inside a ring with an even gap all the way around. Both lie flat on the build plate.", 134, b, "The pin and the ring print together, already assembled. The gap is drawn larger than it is.")


DRAW = {f.__name__: f for f in (printer, back, toolhead, route, preview, angle, letters, orient, support, treenormal, cutaway, dome, squish, water, swaps, wastebars, mesh, fit, coldpull, oil, bow, pen, clip, hinge)}
