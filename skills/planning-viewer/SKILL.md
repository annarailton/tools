---
name: planning-viewer
description: Build or revise an interactive 3D before-and-after viewer for proposed changes to buildings or streetscapes. Use with planning application links or reference numbers, architectural drawings, or site photos. Deliver a self-contained HTML viewer and editable model source.
---

Make a comparison that helps someone familiar with a place recognise it and see what changes. Work conversationally. Let the user shape the view while you handle the drawings and the build.

## Recommend a model

For a new site, briefly recommend a model class once the drawings reveal the difficulty. Give one site-specific reason and continue with the selected model. Skip the reminder on routine follow-ups. If the user asks about cost, explain which parts need the stronger model.

- **Balanced multimodal coding model (Sol, Medium reasoning)** by default for clear paired plans and elevations, ordinary extensions, viewer setup, labels and styling.
- **Flagship multimodal reasoning model (Astra, High reasoning)** for conflicting sheets, complex roof geometry, several interlocking buildings or reconstructing a facade from partial photographs. Suggest returning to Sol once the geometry is verified and only small edits remain.

Keep the drawing register, dimensions and agreed choices in the project notes so another model can pick up the work. Use focused drawing crops and inspect the editable source instead of repeatedly loading a whole drawing set or generated HTML.

## Have a conversation

- Start with what they sent. Inspect the link, files or current viewer before asking for information you can find. For a new site, ask about the most consequential open choice early. Keep looking up independent facts while they answer.
- Ask **one focused question at a time**. Give a recommendation and a concrete reason tied to this site. Use a structured question with the recommended answer first when available. Otherwise ask directly in chat so “yes” works. Wait for the answer before moving down that branch. An acknowledgement from the question tool only means the question was sent.
- Be forthcoming. Share a useful discovery, spell out the trade-off and ask when a choice would noticeably affect what someone sees. Use the answer to decide what to ask next. Skip settled questions and routine technical details. If the user wants you to decide, state your assumptions and proceed.
- For example, “Who’s this for? I’d start with local residents so we can use familiar landmarks and plain language.” Later, “The new floor is hidden from the pavement. Shall we start just above the houses opposite so you can see the change to the roofline?” If the audience is a neighbour, ask which outlook matters instead.
- Explore scope, viewpoint, visual detail, nearby buildings, labels, boundaries and small changes as they become relevant. Offer a choice between plausible interpretations if the evidence is ambiguous. When a photo would resolve a gap, say which side or feature you need and why.
- Once a new brief takes shape, sum it up in a few lines. If important choices are still tentative, ask “Shall I build that?” Honour an explicit interview or approval request. If they already asked you to proceed with a clear brief, build it. For a specific revision, apply it directly, keeping previous decisions intact.

## Check the evidence

Read [Drawing checks](references/drawings.md) for new sites or revisions to the plans. Confirm the site, reference and drawing versions. Pair existing and proposed views, recover the scale and orientation, and keep a short record of sources, changes and estimates with the editable model. Surface conflicts that affect the comparison. Never fill a missing scheme with a plausible invention.

## Build and show it

For a new project copy [the viewer starter](assets/viewer/) into a writable project folder. Read [Modelling and verification](references/modelling.md) for the build commands, coordinates, materials and tests. Replace the fictional example with site-specific geometry. For an existing project, edit its source and rebuild. Keep the installed skill clean.

Offer the following starting point when the user has no existing preference.

- A self-contained local HTML file with Before and After, drag, pinch, scroll and keyboard controls. Start on After, with optional **Highlight changes** off. Keep the camera fixed across switches.
- Show the exterior from the angle that best explains the proposal. Use natural materials on the subject and plain finishes on context buildings. Offer simple blocks or recognisable rooflines for neighbouring properties when the choice affects how people read the street, skyline or spacing. Use blocks when the extra detail adds little or the roof shape is unclear. Add verified numbers or landmark names when useful. Include nearby fences, trees, walls and access routes where they help people orient themselves.
- Use a short site title and application reference. Keep the footer to one linked line crediting the planning drawings. Put assumptions in the source notes and flag material uncertainty in the handoff. Use honest source wording for private files.

Show a real preview while there is still room to change direction. Pick a view where feedback would help, such as an obstructed approach or a facade reconstructed from one photo. Invite a specific correction. For a revision to an existing viewer, use side-by-side captures of the current model and local draft at the same angle and zoom. An overhead view helps explain changes to rooflines, rear extensions and spacing. Compare the result to the user’s references and address visible problems yourself. When the user annotates a screenshot, match the exact block, side or text span. Preserve other labels and views.

Verify the generated page, then deliver the local HTML and rebuildable source with the evidence notes. Mention any important estimates or checks you could not run. Keep publishing separate unless requested. When publishing a revision to a shared site, use the agreed hosting account and route. Check the live viewer, its index link and any routes or redirects affected by the release.
