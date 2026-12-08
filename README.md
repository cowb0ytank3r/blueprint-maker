# Blueprint Maker

Draw your house, garage or shop from its survey, then turn it into a floor plan with your real tape measurements.

Upload a survey, plot plan or a photo of a sketch. Set its scale, trace the outside walls, type in the lengths you measured, and add interior walls, doors, windows and fixtures. Export a clean PNG or SVG.

Blueprint Maker is a single HTML file. It has no install, no account and no server, and it works offline. Your plans never leave your computer.

**Use it now: https://cowb0ytank3r.github.io/blueprint-maker/** ([see the example](https://cowb0ytank3r.github.io/blueprint-maker/#example))

![The site sheet: two buildings traced over a sample plot plan](docs/screenshot-site.jpg)

![A floor plan with outside and inside wall lengths, numbered corners, doors, windows and fixtures](docs/screenshot-floor-plan.jpg)

## Try it

- **Use it online.** Open https://cowb0ytank3r.github.io/blueprint-maker/. It runs entirely in your browser. Nothing you upload is sent anywhere, and your work is saved in that browser.
- **Run it locally.** Download this repository (Code → Download ZIP), unzip it, and open `index.html` in a browser.
- **Host your own copy.** Put the folder on any static host. GitHub Pages works: Settings → Pages → Deploy from a branch → `main` / root.
- **See the example.** Click **Open the example** on the start screen, or open `index.html#example` ([online](https://cowb0ytank3r.github.io/blueprint-maker/#example)). The example is a made-up cottage and garage traced over [`examples/sample-plot-plan.png`](examples/sample-plot-plan.png).

When `index.html` is opened straight from disk, browsers block it from reading files next to it. In that case the example opens without its plan image. To get the plan image too, either host the folder or drop `examples/example-project.json` onto the page.

## What it does

- **Traces from your plan.** Upload a survey, plot plan, site plan, or a photo of a hand sketch. Set the scale from any known distance, then click around each building's outside corners. Walls stay square to each other unless you want them slanted.
- **Corrects lengths with real measurements.** Click any outside wall and type the length you measured. The corner moves and everything inside follows. Outside and inside lengths show side by side, and inside lengths account for the wall thickness.
- **Draws the inside of each building.** Interior walls snap to wall faces. Doors and windows drop into the nearest wall and face the right way. Fixtures sit flush against walls.
- **Comes with a parts palette.** Includes:
  - doors: single, double, sliding, pocket, cased opening, garage overhead;
  - windows;
  - kitchen and bath fixtures;
  - utilities: panel, boiler, oil tank, water heater, AC, washer, dryer, sump;
  - stairs, posts, chimneys, cellar doors, steps;
  - cars, a lift, a workbench and furniture.
- **Shows two orientations.** *As drawn* keeps everything turned the way the survey is drawn. *Straight* squares a building up with the screen for drawing.
- **Names walls.** Corners are numbered. Walls get compass names (NE wall, SW wall…) from the plan's north arrow, and you can rename any of them.
- **Supports both unit systems.** Feet-and-inches or metric, switchable at any time.
- **Exports.** PNG (high resolution) or SVG, with a title block and north arrow.
- **Saves.** Work saves automatically in the browser. **Save file** writes the whole project, including pictures, to a single `.json` file you can open on any computer.
- **Keeps reference pictures.** Store aerial photos, measurement notes and the survey with the project.

## How to use it

1. **Upload your plan.** Click **Upload a plan or survey**, or drop an image onto the window. PNG and JPG work. For a PDF, open it in Preview or any PDF viewer, export the page as PNG (or take a screenshot), and upload that.
2. **Set the scale.** Click two points a known distance apart, then type that distance and press Enter. Lot lines with a length written on them work well, as does the plan's scale bar. The longer the distance, the more accurate the scale.
3. **Set north** (optional). Click the tail of the plan's north arrow, then its tip. Walls then get compass names. You can also type the angle in the Site panel.
4. **Trace each building.** Choose **Trace** (`B`) and click each outside corner in order.
   - The first wall can point any direction. The rest stay square to it.
   - Hold `⌥` (Alt) for a slanted wall, or `⇧` (Shift) to keep the first wall to 15° steps.
   - Click the first corner again, or press Enter, to finish. `⌫` removes the last corner.
5. **Correct it with your tape measure.** Double-click a building, or use the tabs at the top, to open its sheet. Click an outside wall and type the length you measured, outside or inside. Drag a selected wall to move it in or out.
6. **Draw the inside.**
   - **Wall** (`W`): drag to draw interior walls.
   - **Palette**: drag doors, windows and fixtures onto the drawing.
   - **Label** (`T`): name the rooms.
   - **Measure** (`M`): add dimensions.
7. **Export or save.** **Export PNG** or **SVG** makes a clean drawing of the sheet you're on. **Save file** keeps the project.

No plan? Start with a rectangle or L-shape and type in your measurements, or trace freehand on the empty grid.

### Typing lengths

Every length box accepts these formats:

| Type this | Means |
|---|---|
| `150` | 150 inches (in metric mode, 150 cm) |
| `12'6"` · `12' 6"` · `12-6` · `12ft 6in` | 12 feet 6 inches |
| `12'6 1/2"` · `6.5"` · `12.5'` | Fractions and decimals |
| `380cm` · `3.8m` · `3800mm` | Metric, in either mode |

Lengths are stored in inches and shown to the nearest ¼", or to the centimetre (millimetre for inside lengths) in metric.

### Keyboard

| Key | Action |
|---|---|
| `V` `B` `C` `N` `M` `H` | Select, Trace, Set scale, Set north, Measure, Pan (site) |
| `V` `W` `M` `T` `H` | Select, Wall, Measure, Label, Pan (building) |
| `R` | Rotate the selected fixture or label 90°, or flip a door/window to the other face |
| `F` / `⇧F` | Flip a door's hinge side / swing side |
| Arrows | Nudge by the snap size (`⇧` for 12" / 30 cm) |
| `⌘D` / `Ctrl+D` | Duplicate |
| `⌫` / `Delete` | Delete the selection (or the last corner while tracing) |
| `⌘Z` / `⇧⌘Z` | Undo / redo |
| `⌘S` / `Ctrl+S` | Save the project file |
| `0` · `+` · `−` | Fit · zoom in · zoom out |
| `Space` + drag, right-drag | Pan |
| `Esc` | Cancel, step back, or deselect |

On a trackpad, pinch to zoom and scroll with two fingers to pan. With a mouse, the wheel zooms.

## Your data stays with you

- Blueprint Maker makes no network requests. The only exception is **Open the example**, which loads `examples/example-project.json` from the same folder.
- Your project is kept in this browser's local storage, and pictures in its IndexedDB, on your computer only. Clearing site data, or using a private window, erases them. Use **Save file** to keep a copy.
- Project files are plain JSON with pictures embedded as data URLs. Anyone you send one to can see your plans and pictures.

## Tips

- **Photos of paper plans.** Shoot straight down, in even light, with the whole sheet in frame. Perspective skews lengths: set the scale from a long line near the middle of the sheet, and correct the walls with tape measurements afterwards.
- **Plan as "Lines" or "Photo".** *Lines* turns the plan into faint ink over the blueprint so your drawing stands out. Use *Photo* for aerial images.
- **Hide the plan inside buildings** blanks the survey's hatching under a traced building, so the floor plan reads cleanly.
- **Scale set wrong?** Set it again. Buildings you've traced can resize to match.
- **Wall thickness.** Outer walls default to 6" (15 cm), and new interior walls to 4½" (11.5 cm). Both can be changed. Inside lengths assume that thickness at each end.

## Project file format

A saved project is JSON:

```jsonc
{
  "app": "blueprint-maker", "v": 2, "saved": "2026-01-01T12:00:00Z",
  "doc": {
    "name": "My property", "units": "imperial",   // or "metric"
    "north": 345,                                  // degrees clockwise from up on the plan
    "plan": { "id": "img…", "name": "survey.png", "w": 1800, "h": 1400,
              "scale": 1, "x": 0, "y": 0, "rot": 0, "calibrated": true },  // scale = inches per plan pixel
    "refs": [ { "id": "img…", "name": "aerial.jpg" } ],
    "buildings": [ {
      "id": "house", "name": "Cottage", "t": 6,                       // outer wall thickness, inches
      "pts": [ { "x": 0, "y": 0 }, { "x": 384, "y": 0 }, … ],         // outside corners, clockwise, inches
      "site": { "x": 560, "y": 430, "rot": 20 },                      // where corner 1 sits on the plan, and the turn
      "wallNames": [ null, "Street side", … ],
      "items": [ { "type": "wall" | "door" | "window" | "fix" | "text" | "dim", … } ]
    } ]
  },
  "view": { … },                                   // sheet, orientation and display settings
  "images": { "img…": "data:image/png;base64,…" }
}
```

- Each building has its own coordinate system, in inches. **x** runs along wall 1→2, and **y** goes into the building.
- `site` places that system on the plan: translate to (x, y), then rotate by `rot` degrees.
- Items use the same building coordinates.

## Repository layout

```
index.html                    the whole app (HTML, CSS and JavaScript, no dependencies)
examples/sample-plot-plan.png a fictional plot plan for trying the trace workflow
examples/example-project.json the finished example project
tools/make_example.py         regenerates both example files (needs Pillow)
docs/                         screenshots
```

## Limits

- Each building is one floor. For a second floor or a basement, add another building with the same outline.
- Walls are straight. Outer walls can meet at any angle, but interior walls, snapping and fixtures assume square corners.
- Very large images are reduced to 4096 px on their long side when uploaded.
- It's built for current desktop browsers (Chrome, Edge, Safari, Firefox) and has been tested most in Chrome. It opens on tablets and phones, but a mouse or trackpad is much easier.

**Not for construction.** Blueprint Maker is for planning, sketching and keeping track of your own place. Its drawings aren't surveys or construction documents. Don't use them for property lines, permits or structural work. Check anything that matters with a licensed surveyor, architect or engineer.

## Contributing

Issues and pull requests are welcome. The app is deliberately one file with no build step: edit `index.html` and reload. Please keep it dependency-free and offline. Before opening a pull request, check the example project and a fresh upload in at least one browser.

## License

[MIT](LICENSE)
