# Pages beta — protected static release
Branch feat/pages-beta · ask-on-risk, ~265 lines · local Python 3 + FFmpeg build, browser verification.
## Specs
S1 “el domini és humanforged.dev” — assume desplacament.humanforged.dev per proposal. No remote session authorized.
S2 “fes tota aquesta preparació per a producció, optimitza les imatges” — isolated release, CSP, caching, 404, version and social metadata.
S3 “prova les tres partides completes al navegador abans de pujar-ho a Cloudflare.” — 36 months each, check network and mobile.
S4 “vull que m'expliquis tots el socnceptes de guertat que implementis” — explain controls and limits in chat.
## Tasks
T1 S1–S4 inline, open: one integrated release pipeline with integrity hashes generated from final assets. Independent security verifier required.
## Log
L1 Sí, el domini és humanforged.dev. Genial, fes tota aquesta preparació per a producció, optimitza les imatges i prova les tres partides completes al navegador abans de pujar-ho a Cloudflare.

vull que m'expliquis tots el socnceptes de guertat que implementis m'interessa per exemple el tema de les capçaleres no sé que és uns CSP estricta, etc...
L2 Baseline: no dist or headers; web has 25,407,081 bytes and inline SVG style. No existing release runner. Engram mirror pending.
