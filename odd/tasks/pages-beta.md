# Pages beta — protected static release
Branch feat/pages-beta · ask-on-risk, ~265 lines · local Python 3 + FFmpeg build, browser verification.
## Specs
S1 “el domini és humanforged.dev” — assume desplacament.humanforged.dev per proposal. No remote session authorized.
S2 “fes tota aquesta preparació per a producció, optimitza les imatges” — isolated release, CSP, caching, 404, version and social metadata.
S3 “prova les tres partides completes al navegador abans de pujar-ho a Cloudflare.” — 36 months each, check network and mobile.
S4 “vull que m'expliquis tots el socnceptes de guertat que implementis” — explain controls and limits in chat.
## Tasks
T1 S1–S4 inline, complete a12c251: one integrated release pipeline with integrity hashes generated from final assets. Independent security verifier required.
## Log
L1 Sí, el domini és humanforged.dev. Genial, fes tota aquesta preparació per a producció, optimitza les imatges i prova les tres partides completes al navegador abans de pujar-ho a Cloudflare.

vull que m'expliquis tots el socnceptes de guertat que implementis m'interessa per exemple el tema de les capçaleres no sé que és uns CSP estricta, etc...
L2 Baseline: no dist or headers; web has 25,407,081 bytes and inline SVG style. No existing release runner. Engram mirror pending.
L3 Local ZIP vapor-e1114c46ba0573f7.zip: 32 entries, 8,593,199 unpacked bytes. HTTP checks passed for all assets, cache rules, hashes, 404 and 11 script names/order. No remote verification.
L4 Browser: 36 distinct months and epilogues per role. Laia 92 actions, Direcció 86, Govern 86 at 360px. No console errors or warnings during games; local script/image/stylesheet origins. All six interiors loaded. Security explained to user.
L5 Independent verifier approved with notes. High risk (local FFmpeg process), review granted, four lenses approved and acknowledged for exact tree d8316a36fa210d7fb251d41072ca64caad4df071. 174 lines. Follow-ups: atomic ZIP replacement and script identity guard. Cloudflare deployment not authorized.
