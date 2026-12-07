# /documentary — 2.5D cinematic documentary (DRAFT, being tuned with Jan)

A true story told like a museum documentary: painted, textured 2D layers placed in depth and filmed by a moving 3D camera
(parallax), with depth of field, film grain and warm/cold light. Use it for history, mysteries, heists, escapes, disasters, famous
people's moments. Not for "how X works" (use how-it-works) or science (flat-science).

## Rules decided so far (Jan, 2026-12-07)
- **No letterbox bars.** Full 9:16 frame.
- **Everything has texture**: paper/film grain on every layer, scratches, dust, vignette. Nothing clean or sterile, no flat 3D boxes.
- **2.5D, not 3D models**: each scene = 5–8 painted layers at different depths (sky, far land, the main place, mist, water/ground,
  foreground figures, a very close blurred foreground element). The 3D camera moves through them so they shift against each other.
- **The camera never stops** and feels like a real operator: slow push or drift + small handheld sway; on water it rises and falls
  with the swell. Between scenes it travels (push through, whip, fly over) instead of a hard cut.
- **Depth of field**: what the shot is about is sharp, the rest is blurred; focus may pull during a shot.
- **People are alive**: they move a little all the time (breathing, bobbing on waves, a head turning towards a light, a hand moving).
- **People are visible, not just black shapes**: show their form, clothes, hair, light falling on them (rim light, a lamp, a
  searchlight). Use pure silhouettes ONLY when the customer asks for silhouettes. Painted/illustrated people only, never photoreal
  faces of real people, never real photos.
- **Places look like the real place**: draw the real silhouette and landmarks (Alcatraz: cellhouse on top, lighthouse, water tower,
  terraced buildings down to the cliffs), not a generic box.
- **Typography**: serif-italic words that fade in one by one (the spoken line), a typewriter/mono place-and-time stamp
  ("SAN FRANCISCO BAY · JUNE 11, 1962 · 22:00"), a huge serif year with a red underline, torn yellow paper labels with red text.
- **Evidence scenes**: objects on a dark wooden table or an old case file under a lamp (not a green cutting mat), a red magnifier
  band revealing a detail.
- **Honesty notes** on dramatised pictures: "Dramatised", "Illustration".

## Learned on Alcatraz v3/v4 (2026-12-07)
- **Camera = one smooth Hermite path per shot** (keys [t, pos, look], Catmull-Rom tangents, linear run-out past the ends), never ease-in/ease-out per shot: that is what made v2 feel choppy. Cuts are hidden inside parallax wipes (smoke layers at 3 depths, prison bars at 4 depths, searchlight flash), the camera keeps moving through them.
- **Real lens**: every painted plane gets thin-lens depth of field (focal length from FOV, f-stop per shot, focus distance keyed or auto = distance to the look target), rendered as texture mip blur; rack focus = changing focus keys.
- **Film pass over everything**: render target with mipmaps -> grain (2 sizes, per frame), dust specks, hairs, occasional scratch, warm halation/bloom, gate weave, chromatic edges, split-tone (teal shadows, amber highlights), lifted-but-deep blacks, vignette. Clamp before the contrast curve (otherwise bright paper turns blue).
- **Painterly brush pass** (`painterize`) on every painted canvas: thousands of short strokes that pick up the colour underneath.
- **People**: real anatomy (square shoulders wider than the head x3, neck, hanging arms, cap brims), hair covering the back of the head when seen from behind, rim light only on the lit side (shape minus itself shifted away from the light). Never full outline glow.
- **Objects lie in 3D** (horizontal planes on a table/bed/sand with contact shadows), seen from above at an angle: reads far better than upright cut-outs.
- Review every version with an independent reviewer agent (reference sheet + 15 frames) before sending.

(Kit, shot grammar and /story integration follow once the look is approved.)
