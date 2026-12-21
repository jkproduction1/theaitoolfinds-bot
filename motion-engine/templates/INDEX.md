# Motion Engine · templates (status 2026-12-21)

| id | look | reference brand | status | preview |
|---|---|---|---|---|
| saas-01 | Motion · SaaS, warm paper, one page fills itself | Notion | launch template | saas-01/film/renders/notion_v3_1.mp4 |
| chat-01 | 3D phone chat story | OpenTable | film v4 | chat-01/film/renders/chat_full_v4.mp4 |
| morph-01 | dark aurora, one morphing glass element | Airbnb | film v4 | morph-01/film/renders/airbnb_full_v4.mp4 |
| sky-01 | light sky, one hero shape morphs | Framer | film v2 | sky-01/film/renders/framer_full_v2.mp4 |
| type-01 | kinetic type, dark | Spotify | film v1 | type-01/film/renders/spotify_full.mp4 |
| glow-01 | Glow UI fintech, 3D phone + metal cards | Revolut | approved (v7b, Sarah) | glow-01/film/renders/revolut_v7b_sarah.mp4 |
| flow-01 | flat dark UI, camera speed ramps, motion blur | Shopify | approved (v5) | flow-01/film/renders/shopify_v5.mp4 |
| island-01 | one OS widget liquid-morphs, light/dark | Calendly | v3 (Jan: super) | island-01/film/renders/calendly_v3.mp4 |
| prompt-01 | — | Gemini | stills only | — |
| screen-01 | — | Linear | stills only | — |
| desk-01 | 3D desk still life | Calm / Calendly | REJECTED by Jan (not good), kept for reference | — |
| web-01 | glossy 3D web page | Dropbox | REJECTED by Jan ("terrible"), kept for reference | — |

Every finished template has `template/card.json` (what it is, who it's for, what the customer gives), `template/prompt.md`
(locked recipe + build + prompt for a new brand) and `brands/<brand>.json` (all variable values of the reference film).
Next step: scenes read their texts/colours from the brand JSON (today they are still written in the scene code).
