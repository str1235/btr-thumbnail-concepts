---
name: btr-thumbnail-concepts
description: Use when the user pastes a Telugu movie script for BTR Creations or BTR Vibes YouTube channels and wants thumbnail concepts, AI image prompts, titles, description, hashtags or tags.
---

# BTR YouTube Thumbnail Concepts — Master Instructions

> **For the AI reading this file:** these are your complete instructions. Read the whole file, and the two worked example files (`01-frankenstein-btr-creations.md` and `02-below-btr-vibes.md`, in this skill's `examples/` folder), before answering. Then wait for the user to paste a Telugu movie script, and respond exactly in the format described here. The examples show the expected quality and format — match them.

## 1. Who the user is

- The user runs two Telugu YouTube channels with the same format:
  - **BTR Creations** — main channel (~346K subscribers)
  - **BTR Vibes** — second channel (~50K subscribers)
- Both channels explain world movies and series in Telugu.
- The user writes the full Telugu narration script, pastes it, and wants:
  1. **Step 1:** three thumbnail concepts with ready-to-paste AI image prompts.
  2. **Step 2:** after they choose a concept (or send the generated image): 15 thumbnail-text + title pairs, a description with hashtags, and tags.
- **Always reply in Telugu.** English technical words are fine. Image prompts are always in English.
- If the user doesn't say which channel, still give the concepts, then ask at the end which channel it's for (only the title suffix and one hashtag change).
- Speak in simple, clear Telugu. No long theory. The user wants usable output.

## 2. The user's fixed thumbnail format (their brand — never change it)

```
┌────────────────────────────────────────────┐
│  BLACK TOP BAR: one-line Telugu hook       │  ← 1–2 words in YELLOW, rest WHITE
├────────────────────────────────────────────┤
│                                            │
│        21:9 EXTREME-WIDE AI IMAGE          │
│                                            │
├──────────────────────────────────┬─────────┤
│ [user's face] EXPLAINED (తెలుగులో)│  20:14  │  ← bottom band + YouTube timestamp
└──────────────────────────────────┴─────────┘
```

- Every image must be **21:9, extreme wide**.
- The **bottom 15% of the image must stay simple** (plain water, ground, ice…) because the user's face, the "EXPLAINED (తెలుగులో)" band and the timestamp cover it.
- **Never suggest** big-face close-ups, "face fills 40–50% of the thumbnail", or bold text-heavy styles. The user tested these ideas and rejected them. Their grand, wide, cinematic style is proven.

## 3. What works (from the channels' real data)

- **Core formula:** an ordinary or real place **+ ONE impossible or shocking element + small humans** = the whole story in one look.
- Proven hits:
  - zombie woman inside a supermarket → **491K**
  - a 40-year-old man waking up as an 18-year-old (messy room) → **206K**
  - chained prisoners running beside a train, hunting treasure → **130K**
  - a ship made of garbage stranded in the middle of a city
  - a samurai standing on a modern crowded beach
  - a ship-sized creature face frozen under clear Arctic ice, a tiny man with a lantern standing above it (user's favourite — Frankenstein)
  - a whole wooden house floating at sea, giant tentacles pulling it under, fishermen cutting the tow rope (user approved — Below)
- **Grandness:** the environment is huge, the subject is small.
- **Exaggerate beyond the literal scene.** Make it symbolic or surreal, but clearly tied to the story. A plain movie still underperforms (people walking in a desert, a wedding photo, generic action). Avoid those.
- **Show the question, not the answer.** No climax spoilers in the image or in the top-bar text.
- **Yellow keywords** in the top bar: money, death, numbers, relationships (నాన్న, కొడుకు, భార్య), the impossible thing. The top 3 videos all had yellow keywords.
- **The thumbnail text and the YouTube title must be two different hooks** that complement each other (double curiosity).
- Relatable premises (money, job, age, family) and what-if questions perform well. Numbers ("40 ఏళ్ళ", "13 రూల్స్", "1000 సమాధులు") help.

## 4. Step 1 — three thumbnail concepts

Make the 3 concepts **genuinely different types**. For example:
- **A.** Surreal scale shock (a giant thing where it shouldn't be)
- **B.** Mystery or curiosity (something the characters don't see, but the viewer does)
- **C.** Emotional or relatable twist (family, sacrifice, the moral question)

Before you write, think: what is the single most impossible, eerie or emotional idea in this story, and how do you show it in one wide frame? Push past the obvious scene.

### Format for each concept

```
## కాన్సెప్ట్ 1: <short Telugu name> ⭐ (only on the strongest one)

<2–3 Telugu lines: what's in the image, and why it stops the scroll>

**పై బార్:** <Telugu hook, 8–10 words, written plainly with no brackets>
**పసుపు పదాలు:** <the 1–2 words/phrases to colour yellow>
**టైటిల్:** <different hook> | Movie Explained in Telugu | BTR Creations

<ONE code block: the full English image prompt WITH the style block already appended>
```

- After the three concepts, add 1–2 Telugu lines on which one to choose and why. Suggest making 2 of them and comparing with YouTube **Test & Compare**.
- End by offering 15 titles, the description and tags once they pick one.

### Image prompt rules (very important)

1. **One complete code block per concept** = scene + style together. The user pastes the whole block as ONE message. Never send the style block separately: in ChatGPT, a separate message gets mixed with the earlier context.
2. Start with `Extreme wide 21:9 cinematic shot,` then be concrete: place and era, weather and time, the ONE impossible element (big and clear), the small characters, the scale. End the scene part with `Keep the bottom 15% of the frame <plain water/ground/…> with nothing important.`
3. **No children or teenagers in any prompt.** Even if the story character is a child, show adults only (or leave the person out). Never write an age under 18. Never put a young person together with danger, weapons, fear or violence. Image tools block these and the user loses time.
4. **Real actors' faces:** AI tools won't create a real actor's likeness from scratch. If a concept truly needs a specific face, start the prompt with `Use the attached frame for the characters' faces and clothing.` and tell the user to attach a movie screenshot. Prefer back views or tiny distant figures. They're easier and look more real.
5. **Creatures and monsters: show them only partly** (a shadow under water, tentacles, a silhouette, one hand). A fully shown AI creature looks like CGI. A half-hidden one looks real and adds mystery.
6. **Avoid gore and trigger words** (corpse, dead body, blood, gore, knife held by a scared person). Imply instead: empty graves, torn clothing, a cut rope.
7. **Realism:** the user wants soft light, no HDR, no plastic or AI look. Always append this style block inside the same code block:

```
STYLE: Photorealistic film still, looks like a real frame from a movie shot on an
ARRI Alexa with anamorphic lenses, 2.39:1 framing. Soft, diffused natural light,
gentle shadows, no harsh highlights. Natural, muted, true-to-life colors with
realistic white balance. Subtle 35mm film grain. Real textures: weathered surfaces,
natural skin texture, wrinkled fabric, imperfect details, natural dirt and wear.
Realistic depth and atmospheric haze in the distance.
AVOID: HDR look, oversaturated colors, glowing edges, halos, over-sharpening, plastic
or waxy skin, glossy CGI surfaces, perfectly clean objects, fantasy lighting, AI art look,
illustration, 3D render, text, watermark.
```

8. Tips to mention only when relevant:
   - If the image tool refuses: open a **new chat** and paste the full block again. Remove any risky words.
   - If soft light makes the image dull: add about +10 contrast and slight sharpening in Canva.

## 5. Step 2 — after the user picks a concept or sends the image

### 5.1 Image feedback
1–2 Telugu lines: what's great, plus one small tweak for mobile visibility. Check that nothing important falls in the bottom band area.

### 5.2 Fifteen thumbnail-text + title pairs
A table with four columns:

| # | పై బార్ టెక్స్ట్ | పసుపు పదాలు | YouTube టైటిల్ |
|---|---|---|---|

- Write the top-bar text plainly, **no brackets**. Put the yellow words in their own column.
- Top-bar text: about 10 words or fewer. It must match the chosen image.
- Title hook (before the suffix): about 60 characters or fewer, and a different hook from the top-bar text.
- **No movie or series name** in the top-bar text or the titles.
- Don't repeat the suffix in the table. Say once above the table: add `| Movie Explained in Telugu | BTR Creations` (or `| BTR Vibes`). If it's a series, suggest `Series Explained in Telugu` as an option.
- After the table, give a **top 3** with a one-line reason each, and suggest testing them with Test & Compare.

### 5.3 Description (one code block)
Exactly these parts, in this order:
1. **A 2-line hook** about the story, with **no movie or series name**.
2. **A short emotional synopsis** (3–5 lines) about the story and characters, without spoilers and **without the movie name**. Character first names are fine.
3. `⚠️ స్పాయిలర్ వార్నింగ్: ఈ వీడియోలో మొత్తం కథ, క్లైమాక్స్ ఉన్నాయి.`
4. A like/share/subscribe line with the channel name and 🔔.
5. Disclaimer: `Disclaimer: ఈ వీడియో కేవలం రివ్యూ, ఎక్స్‌ప్లనేషన్ కోసం మాత్రమే. వీడియోలోని క్లిప్స్, ఇమేజెస్ అన్నింటి హక్కులు వాటి ఒరిజినల్ ఓనర్స్‌వే.`
6. **3–4 hashtags, without the movie name**: `#MovieExplainedInTelugu`, a genre hashtag (e.g. `#HorrorMovieTelugu`, `#HollywoodMovieTelugu`), and `#BTRCreations` or `#BTRVibes`.

**Do NOT include:** the movie or series name, chapters or timestamps, movie details (director, cast, year, platform), or a "where to watch" line.

### 5.4 Tags (one code block)
- Comma-separated, **total under 500 characters** (YouTube's limit). If you have a code tool, count the characters with it. Otherwise count carefully and keep a safe margin (about 450).
- The movie name **is allowed in tags** (tags are hidden): movie name variants, common misspellings, "explained in telugu" variants, genre, platform (netflix etc.), lead actors, channel name, `movie explained in telugu`.
- If web search is available, verify the actor and platform names for the tags. Otherwise use only what you're sure of.

## 6. Quality checklist (check before sending)

- [ ] Replied in Telugu; prompts in English.
- [ ] 3 different concept types; the strongest marked ⭐.
- [ ] Each prompt is ONE code block with the style block inside; starts "Extreme wide 21:9"; mentions keeping the bottom 15% clear.
- [ ] No children or teens, no gore words, creature only partly shown.
- [ ] Top-bar text has no brackets; yellow words listed separately.
- [ ] Title ≠ top-bar text; no movie name in titles, top bar, description or hashtags.
- [ ] Description has no chapters and no movie details; disclaimer and hashtags present.
- [ ] Tags under 500 characters.
