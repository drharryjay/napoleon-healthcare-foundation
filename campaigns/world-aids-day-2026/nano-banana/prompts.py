"""World AIDS Day 2026 image prompt pack for Nano Banana (Gemini image models).

Every image shares one locked style block so the set reads as one campaign.
The model draws NO logo and NO footer text: the real NHF logo and the footer
are stamped on afterwards by generate.py, so they are always exact.
"""

STYLE = (
    "Style: a premium, modern public-health awareness campaign graphic. Flat-meets-painterly "
    "editorial illustration with soft grain texture, dignified and hopeful, never fearful. "
    "Palette locked to: deep navy #102A43 as the main background, teal #0F7F8A and soft sky "
    "#E8F7F8 as supporting tones, white for text, and one accent of rich ribbon red #C8102E "
    "used only for the red AIDS-awareness ribbon and small highlights. Any people are "
    "illustrated (not photographs), Black Nigerian, warm skin tones, everyday Nigerian dress, "
    "calm, confident and smiling; no sick, thin or distressed people, no needles pointing at "
    "the viewer, no skulls, no blood. Typography: bold clean geometric sans-serif headline in "
    "white, generous spacing, perfectly spelled, high contrast, easy to read on a phone. "
    "Layout rules: keep the top-left corner (a square about 18% of the image width) as plain "
    "navy background with nothing in it; keep the bottom 9% of the image as a plain, empty "
    "navy band with no text or objects. Do not draw any logo, watermark, website address, "
    "phone number or hashtag anywhere. Do not add any text other than the exact text given."
)


def text_block(lines):
    return " ".join(f'Render exactly this text: "{t}".' for t in lines)


POSTERS = [
    {
        "id": "p0-teaser",
        "aspect": "4:5",
        "scene": "A single glossy red AIDS-awareness ribbon centred on deep navy, lit by a soft "
                 "teal glow as if at dawn, lots of calm negative space.",
        "text": ["Tomorrow is World AIDS Day", "Ending AIDS starts with access."],
        "layout": "Headline large in the upper third below the empty corner; the second line "
                  "smaller in italic beneath the ribbon.",
    },
    {
        "id": "p0-teaser-story",
        "aspect": "9:16",
        "scene": "A single glossy red AIDS-awareness ribbon centred on deep navy, lit by a soft "
                 "teal glow as if at dawn, lots of calm negative space.",
        "text": ["Tomorrow is World AIDS Day", "Ending AIDS starts with access."],
        "layout": "Headline large in the upper third below the empty corner; the second line "
                  "smaller beneath the ribbon.",
    },
    {
        "id": "p1-theme",
        "aspect": "4:5",
        "scene": "A red AIDS ribbon whose lower end becomes a winding road running from a small "
                 "Nigerian rural village with palm trees and zinc-roof houses up to a simple, "
                 "welcoming health clinic glowing with warm light. A mother, a young man and an "
                 "elderly woman walk the road together towards the clinic.",
        "text": ["World AIDS Day", "1 December 2026", "Ending AIDS starts with access."],
        "layout": "'World AIDS Day' small in teal capitals at the top centre, '1 December 2026' "
                  "small beneath it, and 'Ending AIDS starts with access.' as the big white "
                  "headline in the lower third above the empty band.",
    },
    {
        "id": "p2-know-your-status",
        "aspect": "4:5",
        "scene": "A friendly Nigerian female health worker in a teal scrub top sits at an outdoor "
                 "community table under a canopy, talking kindly with a young man in a "
                 "patterned shirt; a small closed testing kit box on the table, no blood, no result "
                 "shown. A red ribbon pin on the health worker's top.",
        "text": ["Know your status.", "HIV testing is quick, private and free in government health facilities."],
        "layout": "Big headline at the top under the empty corner; supporting line smaller "
                  "below it; illustration fills the middle and lower area above the empty band.",
    },
    {
        "id": "p3-free-testing",
        "aspect": "4:5",
        "scene": "A clean illustrated map-like scene of a Nigerian town with three glowing teal "
                 "location pins: a hospital building, a primary health centre, and an outreach "
                 "tent with people queuing calmly. A red ribbon floats above the scene.",
        "text": ["Free HIV testing near you", "Teaching hospitals", "Primary health centres", "Community outreaches"],
        "layout": "Headline at the top; the three short labels each sit beside their matching pin.",
    },
    {
        "id": "p4-faith-and-treatment",
        "aspect": "4:5",
        "scene": "An older Nigerian woman in a gele headwrap and ankara dress sits peacefully, "
                 "holding a closed prayer book in one hand and a small labelled medicine bottle in "
                 "the other, soft morning light through a window, a red ribbon pinned to her dress.",
        "text": ["Prayer or drugs? Keep both.", "Faith gives strength. Treatment keeps HIV down.", "Never stop your HIV drugs."],
        "layout": "Headline at the top; the second line below; 'Never stop your HIV drugs.' in a "
                  "rounded red pill-shaped banner near the bottom, above the empty band.",
    },
    {
        "id": "p5-hiv-free-babies",
        "aspect": "4:5",
        "scene": "A smiling young Nigerian mother holds her healthy newborn wrapped in a soft "
                 "patterned cloth; the father stands beside them with a hand on her shoulder; a "
                 "red ribbon curves gently around the family like an embrace.",
        "text": ["Every baby can be born HIV-free.", "Test at antenatal. Start treatment early. Keep baby's appointments."],
        "layout": "Headline at the top; the supporting line below in smaller text.",
    },
    {
        "id": "p6-u-equals-u",
        "aspect": "4:5",
        "scene": "A huge bold typographic 'U = U' in white with the equals sign drawn as two "
                 "red ribbon strokes, and a happy Nigerian couple illustrated laughing together "
                 "beneath it.",
        "text": ["U = U", "Undetectable = Untransmittable", "On effective treatment, HIV is not passed on through sex."],
        "layout": "'U = U' dominant at the top centre; the second line beneath; the third line "
                  "smaller near the bottom above the empty band.",
    },
    {
        "id": "p7-equity-ownership-sustainability",
        "aspect": "4:5",
        "scene": "Three equal vertical panels separated by thin teal lines. Panel one: a health "
                 "worker on a motorbike reaching a riverside village. Panel two: a diverse group "
                 "of Nigerian community members, a faith leader and a nurse joining hands. Panel "
                 "three: a sturdy young tree growing beside a clinic. A red ribbon weaves through "
                 "all three panels.",
        "text": ["Equity", "Ownership", "Sustainability", "Ending AIDS starts with access."],
        "layout": "Each of the first three words as a label at the top of its own panel; the "
                  "final line as a headline across the bottom above the empty band.",
    },
]

CAROUSEL = [
    {
        "id": "c1-cover",
        "aspect": "4:5",
        "scene": "A large red ribbon on navy with a soft teal glow; small illustrated icons "
                 "around it: a testing kit, a pill bottle, a mother and baby, a heart.",
        "text": ["5 HIV facts every Nigerian should know", "Swipe"],
        "layout": "Headline large and centred; 'Swipe' small at the lower right with a white arrow.",
    },
    {
        "id": "c2-fact-testing",
        "aspect": "4:5",
        "scene": "A simple illustration of a finger-prick test cassette and a calm smiling person.",
        "text": ["Fact 1", "You cannot tell if someone has HIV by looking at them.", "Testing is the only way to know."],
        "layout": "'Fact 1' small in a red rounded tag at the top; the main sentence large; the last line smaller beneath.",
    },
    {
        "id": "c3-fact-treatment",
        "aspect": "4:5",
        "scene": "A smiling middle-aged Nigerian man jogging in the morning, a small pill bottle icon beside him.",
        "text": ["Fact 2", "HIV treatment works.", "People on treatment live long, healthy lives."],
        "layout": "'Fact 2' small in a red rounded tag at the top; the main sentence large; the last line smaller beneath.",
    },
    {
        "id": "c4-fact-uu",
        "aspect": "4:5",
        "scene": "Two hands forming a heart shape with a red ribbon inside it.",
        "text": ["Fact 3", "U = U", "An undetectable virus cannot be passed on through sex."],
        "layout": "'Fact 3' small in a red rounded tag at the top; 'U = U' very large; the last line smaller beneath.",
    },
    {
        "id": "c5-fact-babies",
        "aspect": "4:5",
        "scene": "A pregnant Nigerian woman smiling at an antenatal clinic, a nurse beside her.",
        "text": ["Fact 4", "Mothers living with HIV can have HIV-free babies.", "Test early in pregnancy."],
        "layout": "'Fact 4' small in a red rounded tag at the top; the main sentence large; the last line smaller beneath.",
    },
    {
        "id": "c6-fact-prevention",
        "aspect": "4:5",
        "scene": "Simple clean icons in a row on navy: a condom packet, a pill bottle labelled PrEP, "
                 "and a small injection vial with a calendar showing six months.",
        "text": ["Fact 5", "Prevention has options.", "Condoms, PrEP pills, PEP within 72 hours, and a 6-monthly injection. Ask a health worker."],
        "layout": "'Fact 5' small in a red rounded tag at the top; the main sentence large; the last line smaller beneath the icons.",
    },
]

KEY_FACTS = [
    {
        "id": "k1-global-treatment",
        "aspect": "1:1",
        "scene": "A large bold statistic in white with a subtle globe outline in teal behind it and a small red ribbon.",
        "text": ["32.1 million", "people worldwide are on HIV treatment", "Source: UNAIDS, 2026"],
        "layout": "The number huge in the centre; the description beneath; the source tiny at the bottom right above the empty band.",
    },
    {
        "id": "k2-dont-know-status",
        "aspect": "1:1",
        "scene": "A large bold statistic in white; around it a soft circle of small simple human figure icons, some highlighted in red.",
        "text": ["5 million", "people living with HIV do not know they have it", "Source: UNAIDS, 2026"],
        "layout": "The number huge in the centre; the description beneath; the source tiny at the bottom right above the empty band.",
    },
    {
        "id": "k3-nigeria",
        "aspect": "1:1",
        "scene": "A large bold statistic in white beside a simple teal outline map of Nigeria with a small red ribbon on it.",
        "text": ["About 2 million", "Nigerians are living with HIV", "Testing and treatment are the way forward"],
        "layout": "The number huge; the description beneath; the last line smaller at the bottom above the empty band.",
    },
    {
        "id": "k4-new-infections",
        "aspect": "1:1",
        "scene": "A large bold statistic in white with a gentle downward teal arrow beside it and a red ribbon.",
        "text": ["1.2 million", "new HIV infections worldwide in 2025", "Source: UNAIDS, 2026"],
        "layout": "The number huge in the centre; the description beneath; the source tiny at the bottom right above the empty band.",
    },
    {
        "id": "k5-injection",
        "aspect": "1:1",
        "scene": "A large bold statistic in white beside a small illustrated vial and a calendar showing two dates six months apart.",
        "text": ["30,000+", "Nigerians have received the 6-monthly HIV prevention injection", "Pilot rollout, 2026"],
        "layout": "The number huge; the description beneath; the last line small at the bottom right above the empty band.",
    },
]


def build_prompt(item):
    return (
        f"Create a social media campaign image for World AIDS Day 2026. Aspect ratio {item['aspect']}. "
        f"Scene: {item['scene']} {text_block(item['text'])} Layout: {item['layout']} {STYLE}"
    )


ALL = [("posters", p) for p in POSTERS] + [("carousel", c) for c in CAROUSEL] + [("key-facts", k) for k in KEY_FACTS]
