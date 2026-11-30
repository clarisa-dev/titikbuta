# YouTube Shorts Build Check

## Measure overlay text before the full render

- Measure every overlay line at its final font, size and weight before rendering the full video.

- Compare each measured line width with the frame width minus the left and right margins you plan to keep clear.

- Split the line or reduce the font size when a line does not fit, then measure the changed line again.

- Measure again after any wording change, because a shorter spoken line can still carry a wider overlay line.

- Check opening and closing overlays with the same care, since both sit on screen long enough for clipping to show.

## Keep faces and subjects clear

- Read the face position in the clip or photo under each overlay cue before you place the overlay.

- Move the overlay or change the crop when the overlay would cover eyes, a face or the action the narration names.

- Check each photo crop on the raw frame so the subject stays whole and the crop does not cut the context the claim needs.

- Prefer a blurred or extended background over a plain empty background when a vertical crop leaves dead space around the subject.

## Check clip endpoints against the claim

- Play or step through each clip segment end to confirm the payoff action finishes inside the segment.

- Confirm the person visible in the segment is the person the narration and overlay name.

- Extend the segment or choose a different segment when the action ends early or the wrong person carries the claim.

- Check the last spoken word against the segment end so narration is not cut off at the boundary.

## Verify every patch on raw frames

- Extract a raw frame at the exact cue from the rebuilt file after each patch.

- Confirm the text sits inside the margins with clear space at both edges before you call the patch done.

- Confirm the face and subject stay clear in that same raw frame.

- Treat a patch as unfinished when text still touches an edge, and split lines or resize instead of nudging the same layout again.

- Read raw frames rather than contact sheet labels when you judge whether text is clipped.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render one cue frame per overlay before the full render when a package has many overlays, so one cheap pass catches most fit and placement defects.

- Keep a per package list of overlay cues with measured widths, so a later patch starts from measurements instead of memory.

- Reuse a layout that already passed on raw frames when the next package uses the same overlay style.
