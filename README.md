# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b127-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b127-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**: 50 stories across 13 regions, in layout V123 — three full-width hero bands (art left/right alternating), a 5×2 card grid, a labelled world map, 37 more stories, a DATE CHECK strip and a timeline.

## The three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather postponement in the parade's 100-year history; a Thanksgiving storm grounded the giant balloons, gusts to 60 mph. The parade moves to Saturday 28 Nov, 08:30 ET.
2. **IRGC claims 2 tankers hit by mines in the Strait of Hormuz** — Tehran says a supertanker carrying 2 million barrels was among them; the claim is unverified. Brent crude rose to $93.8 a barrel.
3. **Trump's tariff salvo milder than feared — markets rebound** — stocks in Europe and Asia rose as the new duties will not stack on July tariffs; 14 partners face levies, China 20%. STOXX 600 +1.6%, MSCI +0.4%.

## What is in the image

- **Hero bands** — each with a drawn scene, a full deck, a WHY IT MATTERS box in complete sentences, and a stat band. Tags are literal: [C] confirmed, [R] reported, [CL] claim.
- **10 cards** — Gaza (9 killed overnight), Kyiv (ballistic strike on a mall, 7 hurt, 113 drones), Bogor (mine flood, 13 dead, 13 missing), Jerusalem (judge urges the Netanyahu bribery charge dropped), Pyongyang (Kim tours a nuclear plant), Washington (SpaceX cleared for 1M orbital satellites), London (UK net migration falls to 77,000), Moscow (record post-Soviet military budget), Bangkok (oil depot blast hurts 7), Cologne (2 held over a synagogue plot).
- **ALSO — 37 more stories**, each tagged [C]/[R]/[CL]; every item dated 25 Nov carries [CL] plus the explicit text "25 Nov".
- **DATE CHECK** — 7 stories deliberately left out because they are not 26 Nov news: COP31 failing (22 Nov), the Shenzhou-24 launch (25 Nov), the Cairo tanker blast (25 Nov), the Cartagena hostages freed (25 Nov), the Australia–Solomon Islands pact (25 Nov), UK energy prices +26% (25 Nov), Huawei convicted (24 Nov).
- **Map** — 10 places pinned on a world map, each label placed only after a per-letter pixel check against every dot.
- **Timeline** — six moments of the day, each at most 28 characters, none overlapping, and the first label clears the section header.

## Sources

Reuters, AP, BBC, CNN, Xinhua, NPR, UKMTO, ONS, FCC. All events happened on, or were first reported on, 26 November 2026 unless the image itself notes otherwise.

## How it is built

`gen.py` (Pillow) renders `entry.png` at build time and asserts, among other things: every deck and WHY box fits in full with no word lost, the deck ends above the WHY box, every ALSO item fits its column, every map dot sits on land with labels clear of every dot pixel-by-pixel, every timeline item fits its slot, and the forbidden strings and numbers never appear. `main.py` is standard-library only: it copies `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png`.

## Verification

- `python3 gen.py` — renders deterministically (same sha256 on repeat runs) and prints the size and sha256.
- Size limit: 1024×1024 px, under 1 MiB.
- Stdlib-only simulation: fresh venv without Pillow, different working directory, empty output directory, read-only repo copy — `main.py` exits 0 and the output sha256 matches the repo file.
