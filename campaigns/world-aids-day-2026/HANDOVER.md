# World AIDS Day 2026: session handover (30 November 2026, about 4:15 pm WAT)

Read this first in the new session. Everything lives on GitHub: repo `drharryjay/napoleon-healthcare-foundation`, branch `claude/wonderful-bell-1w2gjc`, folder `campaigns/world-aids-day-2026/`.

## Key decisions already made
- Theme: "Ending AIDS starts with access" (UNAIDS/WHO). Local DELSUTH theme adds "Equity, Ownership, and Sustainability".
- Partner: DELSUTH HIV Management Team + Department of Community Medicine (testing, linkage). NHF does mobilisation and communication.
- Branding: campaign posters carry the **NHF logo only**. The DELSUTH logo appears only on the post-event report.
- Dr Harriet gives the keynote health talk at the DELSUTH programme on 1 December.
- Images were made in the Gemini app with the prompts in `GEMINI-PROMPTS.md`, then reviewed and fixed by Claude.

## Files
| File | What it is |
|------|-----------|
| `STRATEGY.md` | Full strategy, DELSUTH partnership roles, follow-up plan to March 2027, M&E indicators |
| `CAPTIONS.md` | **Every caption (Facebook/Instagram + X) with posting times.** Use this for scheduling. |
| `GEMINI-PROMPTS.md` | Image prompts (style message + 20 prompts) |
| `approved/` | Approved images (see table below) |
| `../../public/downloads/nhf-world-aids-day-2026-guide.pdf` | 10-page PDF community guide (on branch, not yet live on website) |
| `guide/` | HTML source and build script for the PDF |

## Images: status
All 20 images are reviewed and approved. Saved in `approved/` unless marked "on Dr Harriet's computer only" (they must be taken from her working folder `NHF World AIDS Day 2026 / 02 Posters and Carousel`).

| Post | File | Note |
|------|------|------|
| Teaser feed (P0) | `approved/p0-teaser.jpg` | Already uploaded to vidIQ library, imageId `e9bf1fa6-f488-406d-a320-a9ff7a3e911b` |
| Teaser tall/Status (P0b) | on Dr Harriet's computer only | WhatsApp Status: post manually from phone |
| Theme (P1) | `approved/p1-theme.jpg` | |
| Know your status (P2) | on Dr Harriet's computer only | |
| Free testing near you (P3) | `approved/p3-free-testing.jpg` | |
| Prayer or drugs? Keep both (P4) | on Dr Harriet's computer only | |
| HIV-free babies (P5) | `approved/p5-hiv-free-babies.jpg` | |
| U = U (P6) | `approved/p6-u-equals-u.jpg` | |
| Equity, Ownership, Sustainability (P7) | `approved/p7-equity-ownership-sustainability.jpg` | **Use this fixed version**, not the `-ORIGINAL` one (cap removed from the priest) |
| Carousel cover (C1) | on Dr Harriet's computer only | |
| Carousel Fact 1 (C2) | on Dr Harriet's computer only | |
| Carousel Fact 2 (C3) | `approved/c3-fact-treatment.jpg` | |
| Carousel Fact 3 (C4) | on Dr Harriet's computer only | Optional: redo hands in darker skin tone |
| Carousel Fact 4 (C5) | on Dr Harriet's computer only | |
| Carousel Fact 5 (C6) | `approved/c6-fact-prevention.jpg` | **Use this fixed version** (rainbow vial cap recoloured teal) |
| Key fact 32.1 million (K1) | `approved/k1-global-treatment.jpg` | |
| Key fact 5 million (K2) | `approved/k2-dont-know-status.jpg` | |
| Key fact about 2 million Nigerians (K3) | `approved/k3-nigeria.jpg` | |
| Key fact 1.2 million (K4) | `approved/k4-new-infections.jpg` | |
| Key fact 30,000+ injection (K5) | `approved/k5-injection.jpg` | **Use this fixed version** (source line: "NASCP, November 2026") |

Carousel order: C1 cover, C2 Fact 1, C3 Fact 2, C4 Fact 3, C5 Fact 4, C6 Fact 5.

## Posting schedule (WAT); captions in `CAPTIONS.md`
| When | Post | Platforms |
|------|------|-----------|
| Mon 30 Nov, 8:00 pm | Teaser P0 (+ P0b on WhatsApp Status) | Facebook, Instagram, X, WhatsApp Status |
| Tue 1 Dec, 7:00 am | Theme P1 + CEO statement | Facebook, Instagram, X |
| 9:00 am | Carousel C1 to C6 | Facebook, Instagram |
| 11:00 am | Key facts K1 to K5 as one album | Facebook, Instagram (X: one card every 90 minutes) |
| 12:30 pm | Live DELSUTH keynote coverage (real photos, add one line from the talk) | Facebook, Instagram Stories, X |
| 1:00 pm | Free testing P3 + PDF guide link | All |
| 3:00 pm | Prayer or drugs P4 | Facebook, Instagram, X |
| 5:00 pm | HIV-free babies P5 | Facebook, Instagram, X |
| 5:30 pm | Announce 7 pm Live | Facebook, Instagram |
| 6:30 pm | U = U P6 | Facebook, Instagram, X |
| 7:00 pm | "Ask the Doctor" Facebook/Instagram Live | Facebook, Instagram |
| 9:00 pm | Equity, Ownership, Sustainability P7 (closing) | Facebook, Instagram, X |
| Know your status P2 | Spare: use as a Story or on 2 December | |

Tick "Made with AI" (Meta) on every Gemini image.

## Scheduling: where it stopped
- Dr Harriet wants Claude to schedule everything on her behalf (she will not schedule herself).
- vidIQ route was tried: Instagram connected as **@dr_harryjay (her personal account)**, not confirmed as the account to use. **Facebook Page "Napoleon HealthCare Foundation" failed to connect** ("link already used") twice.
- Network host `mcp.vidiq.com` was added to the cloud environment so image uploads to vidIQ work from cloud sessions.
- New plan: start a session on Dr Harriet's own computer with access to her Chrome browser (logged into Facebook and Instagram) and schedule directly in **Meta Business Suite** (business.facebook.com → Planner / Create post → Schedule), which covers both the Facebook Page and the linked Instagram.
- Open question to ask first: which Instagram account to post to (NHF account, or @dr_harryjay).

## Still to do after scheduling
1. Short narrative video "The Long Road to the Clinic" (script in `STRATEGY.md`, section 7).
2. Add a World AIDS Day topic to the website Health Hub with a download button for the PDF guide, then merge to `main` so it is live.
3. Confirm the PDF's infant-feeding wording with the DELSUTH HIV team.
4. Post-event report (with DELSUTH logo) by 10 December.
