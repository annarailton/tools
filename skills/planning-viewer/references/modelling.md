# Building the comparison

Copy the contents of `assets/viewer/` to a fresh source folder for the project. Work in the copy. Run these commands from that folder.

```sh
python3 model.py comparison.html
node check.cjs comparison.html
```

The build uses just Python 3 and its standard library. The optional browser checks use Node.js, Playwright and Chrome. Set `CHROME_CHANNEL=chromium` for Playwright Chromium. Use an available browser and the checks below if those tools are missing.

## Replace the example

`model.py` is a runnable fictional house extension. Keep the rendering code in `viewer.html` and the face builder in `geometry.py`. Replace the example site, title, subject, description, address labels, camera and scene ID. Use a stable unique ID per project for session storage. Supply the public drawings URL including the application key. With no URL, set `credit` to a short plain-text source note.

- Set a local origin in metres near the subject. X and Y are horizontal and Z is up. For `wall`, local E/W are +X/−X and N/S are +Y/−Y. Record how this relates to true north.
- Put retained features in `m.layer = 'common'`. Switch to `'existing'` for things removed or replaced and `'proposed'` for new work. Use `hot=True` on changed boxes, flats and wall elements or `changed=True` on faces. Mark both versions of a replaced element. Keep unchanged portions unmarked. A retained wall behind new glazing needs an actual opening if the view through it matters.
- `m.box(x, y, X, Y, z, H, colour)` takes lower and upper bounds, with absolute top height H. `m.flat(x, y, X, Y, z, colour)` creates a horizontal plane. `m.face(points, colour)` uses ordered convex planar points. Split concave roofs and gables into simple faces. Avoid overlapping coplanar faces that flicker.
- `m.wall('S', y).rect(left, right, sill, head, colour, d=.02)` offsets outwards by d. Horizontal coordinates increase with X on north/south and Y on east/west. Check the handedness from outside. Use shallow reveals, frames, mullions and correct roof pitches before adding surface detail.
- Use lowercase six-digit hex colours without a hash. `materials` maps colours to procedural textures. Unmapped colours stay plain. Codes 1–9 are brick, stone, slate, timber, grass, glass, paving, weathered limestone and dressed stone. Give plain neighbours their own unmapped colour.
- Each label is `[text, [x,y,z], [dx,dy,0], height]`. Centre it just above a horizontal roof or road. The nonzero direction sets the reading axis and height is in metres. Check for spillover and obscured neighbours. The Canvas fallback treats labels at or below zero as ground lettering.
- When adding context rooflines, model the main building and lower rear extensions separately where the evidence supports distinct forms. Keep those buildings in the shared layer so the same context appears in both planning states. The starter draws labels horizontally. For pitched roofs, place a readable label just above the ridge or use a nearby flat surface. Check it from overhead and from the opening view.
- `pivot` is the focal point and `radius` the eye distance. The eye sits along +X at angle 0 and +Y at π/2. Elevation is in radians above horizontal. Start with `overview=pivot`, `pullback=0` and `obstacles=[]`. The opposite view blends towards overview and adds pullback. For an obstruction, add a sector `[start, end, minimumElevation, transitionWidth]` in radians within −π to π. Check the full orbit for unintended jumps. The scene always uses the same camera settings in both schemes.

## Verify and package

- Inspect matched Before and After captures at the opening, on the other side, and from above. Check every important change against the relevant sheet. Look for a reversed street, a floating roof, cut-off facades, new terrain covering the ground or a camera inside a neighbour.
- `check.cjs` saves images in `checks/`. It expects visible differences and highlighting in the opening view. For a removal with no new work, test highlighting on Before instead. For identical-looking replacements, check the highlighted state. Adapt the checks if the agreed controls or defaults differ. Add assertions for site-specific landmarks and changes.
- Confirm an orbit and zoom survive switching schemes and a round trip. Try keyboard, phone width, pinch, fallback rendering and an offline local load. Test in a fresh tab to avoid restoring an old angle. Verify the drawings link separately.
- Bundle the edited model and any supporting modules, template, geometry builder, checks and project notes with rebuild instructions. Omit caches, raw downloads, session details and temporary screenshots. Generate the final HTML from a clean copy and verify it matches the delivered file.
