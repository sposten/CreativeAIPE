# The "Pro Enough" Guide to Creating with AI: Music, 3D Models & More

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! A few years ago, "I made a song" meant you could play an instrument, and "I made a 3D model" meant you had spent a few hundred hours learning a modeling program. Today you can type a sentence and get back a finished-sounding song with vocals in under a minute, or upload a drawing and download a textured 3D character you can spin around in a browser. That is genuinely new, a lot of fun, and also a fast way to fill a hard drive with forty versions of something that is almost what you wanted.

This guide is for students, young engineers, indie game makers, musicians, makers with a 3D printer, and anyone else who wants to use these tools on purpose rather than by slot machine. We focus on three featured tools that cover two very different crafts: **Suno** for music, and **Meshy** and **Tripo** for 3D models. Along the way we give honest context on the rest of the field (image, voice, sound-effect and video generators) without pretending to cover every app that launched last Tuesday.

Being **Pro Enough** here does not mean memorizing magic prompts. It means understanding roughly how these generators work, so their quirks stop being mysterious; running a repeatable creative loop (intent, prompt, generate many, select, edit, finish); knowing how to *finish* the output in real tools like a DAW and Blender, because the generator almost never hands you the final file; and knowing the rules: who owns what, what you can sell, what platforms expect you to disclose, and where the ethical lines are.

The guide has six parts. **Part 1** covers how generators work and the creative loop. **Part 2** is music with Suno, from song structure to finishing in a DAW. **Part 3** is 3D with Meshy and Tripo: meshes, textures, formats, rigging, and comparing tools fairly. **Part 4** is finishing: Blender cleanup, 3D printing, game engines and the web. **Part 5** is the running project, **"Priya's Mascot Launch"**: one solo game developer makes a theme song and a title-screen loop in Suno, generates her mascot in both Meshy and Tripo and compares them, cleans the winner up in Blender, prints a figurine, and ships a launch web page with the model and the music. **Part 6** covers rights, ethics and a troubleshooting playbook for when the AI won't give you what you want.

Nothing in this guide requires you to spend money, and every exercise has a free path. Where a paid plan matters (usually for commercial rights), we say so.

*Last updated: December 2026. The latest edition always lives at [proenough.com/guides](https://proenough.com/guides/). This field changes monthly: model versions, plan prices, credit costs, feature names and especially terms of service. Treat every specific number here as a snapshot and check the vendor's current pricing page and terms before you rely on it.*

---

## Part 1: How Creative AI Actually Works

### 1. Why Create with AI? (And the 90-Second History)

Generative tools are useful for the same reason a sketchbook is useful: they make trying things cheap. A songwriter who can hear five arrangements of a chorus in ten minutes learns faster which one the song needs. A game developer who can see her character as a 3D model on day one finds out early that the proportions don't read from a top-down camera. The output is not the point; the *speed of the feedback loop* is.

They are also useful for people who have taste but not (yet) technique. Maybe you can hear exactly the kind of chiptune-meets-folk theme your game needs but can't play guitar. Maybe you can draw a great character in 2D but have never opened a 3D program. Generators let you get something real into the world while you build the craft underneath it, and this guide keeps pushing you toward building that craft, because the people who get the best results from AI tools are the ones who know what "better" sounds and looks like.

And the honest flip side: these tools produce a lot of mediocre, generic work very quickly. They have trouble with specifics (the third word of your chorus, the number of fingers on a hand, a thin sword blade that has to survive a 3D printer). They raise real questions about training data, credit and income for working artists. You will be a better creator, and a better citizen of creative communities, if you know all of that going in. We spend all of Part 6 on it.

#### The 90-Second History

1. **1950s–1990s: rules and randomness.** Composers and programmers experimented with algorithmic music almost as soon as computers existed, and 3D graphics grew up through the 1970s–80s with hand-built polygon models and procedural textures (noise functions that make convincing marble and clouds). Everything was either hand-made or rule-based.
2. **2014–2019: neural networks learn to imitate.** Generative adversarial networks (GANs) made the first convincing fake faces. Research models generated raw audio and short melodies. The results were impressive demos but hard to control.
3. **2020–2022: diffusion and transformers go mainstream.** Transformer language models showed that predicting "what comes next" at huge scale produces surprisingly capable systems. Diffusion models learned to turn noise into images guided by a text prompt, and text-to-image tools reached the public in 2022.
4. **2023–2024: other media follow.** Text-to-music services that generate full songs with vocals launched (Suno's public product among them), and the first wave of text-to-3D and image-to-3D services appeared. Record labels filed copyright lawsuits against the music generators in 2024.
5. **2025–2026: from toys to pipelines.** Tools added editing, stems, multi-view input, cleaner topology, rigging, animation and print preparation. Some labels settled with and licensed music generators while other cases continued (Section 35). The question shifted from "can it make something?" to "can it make something I can *finish and ship*?" That's the question this guide answers.

> **Try It Yourself (5 mins):** Write down one small creative thing you'd like to exist in a month: a 30-second theme for a podcast, a desk figurine of your D&D character, a mascot for a club. Write one sentence on *who it's for* and one on *how you'll know it's good*. Keep the card; you'll use it in Section 4.

---

### 2. How Generators Work, in Plain English

You don't need the math to use these tools well, but a rough mental model explains nearly every quirk you'll hit: why the same prompt gives different results, why lyrics get mangled, why 3D models come back lumpy. (The Pro Enough Guide to Building LLMs goes much deeper on transformers and training.)

#### Training: learning what "plausible" looks like

Every generator starts by **training** a neural network on a very large collection of examples: songs, images, 3D shapes, paired with descriptions. Training doesn't store the examples like a library; it adjusts billions of numbers (the model's **weights**) until the network is good at one narrow task, such as predicting the next chunk of audio or removing noise from a picture. After training, the model has a compressed, statistical sense of "what plausible music in this style sounds like" or "what a plausible shape for this description looks like."

Two consequences matter right away. First, a model is only as good as its training data on your kind of request: common genres and common object types come out well; unusual ones come out generic. Second, which data was used, and whether it was licensed, is the center of the legal and ethical debate in Part 6.

#### Diffusion: sculpting a picture out of noise

A **diffusion model** learns to reverse a noising process. During training, it sees an image with a little random noise added and learns to predict and remove that noise; then with more noise; then with nearly pure static. At generation time it starts from pure random noise and removes a little noise per step, dozens of times, each step nudged by your prompt. A sculptor removing marble is a decent picture of it, if the sculptor were working blindfolded from a written description.

![Five panels: random colored noise gradually resolves into a simple lantern icon, labeled pure noise, step 10, step 20, step 30, finished](figures/fig01_diffusion.svg)

*Figure 1. Diffusion in one picture: start from random noise and denoise step by step toward something that matches the prompt.*

Most modern systems do this in a compressed **latent space** rather than on raw pixels or raw audio: an encoder squashes the data into a smaller representation, the diffusion happens there, and a decoder turns the result back into pixels, audio or 3D geometry. That's why outputs sometimes have a characteristic "smeared" detail: the decoder is filling in fine structure the latent didn't pin down.

#### Transformers: predicting what comes next

A **transformer** is the architecture behind large language models. It reads a sequence of **tokens** (chunks of text, or chunks of encoded audio, or patches of an image) and predicts the next one, paying "attention" to every earlier token to decide. Generate one token, append it, repeat. Music generators can treat audio as a sequence of compressed audio tokens and generate them in order, the way a language model writes a sentence. Many current systems combine both ideas, for example a transformer that plans structure and a diffusion-style decoder that renders detail. Vendors like Suno, Meshy and Tripo don't publish full architectures, so treat any confident claim about "exactly how Suno works" with suspicion.

#### Why this explains the quirks

- **Lyrics get mangled** because the model is generating sound that *resembles* singing those words, not reading them aloud like a text-to-speech engine. Uncommon words and dense lines are the first casualties.
- **Hands and thin parts melt** because the model learned "roughly hand-shaped" far better than "exactly five fingers" and has no built-in rule that a 3D object must be printable.
- **Results look generic** when the prompt is generic: with little guidance, the model drifts toward the middle of its training distribution, the most average plausible answer.
- **Details drift between generations** because each run starts from different noise (next section).

> **Try It Yourself (5 mins):** Take any image generator or music generator with a free tier. Give it a deliberately vague prompt ("a song," "a robot") and then a specific one ("a 90 BPM lo-fi hip-hop instrumental with warm Rhodes piano and vinyl crackle"; "a round, palm-sized robot with one big eye, made of brushed copper"). Compare how "average" the vague result is.

---

### 3. Why Outputs Vary: Randomness, Seeds, Variations and Credits

Run the same prompt twice and you get two different results. That is a feature, and once you understand it you'll stop fighting it.

#### Seeds and sampling

Generation starts from random noise (for diffusion) or makes random choices among likely next tokens (for transformers). The random starting point is controlled by a **seed**, a number that initializes the random number generator. Same model + same prompt + same settings + same seed = the same result, at least on tools that expose the seed. Many consumer tools (Suno included) don't show you a seed at all; every click is a fresh roll of the dice.

Think of it like shuffling a deck: the prompt chooses which cards are in the deck; the seed is the shuffle. A good prompt stacks the deck in your favor, but you still have to deal a few hands.

#### Knobs that change how wild it gets

Tools expose this randomness through different names:

| You'll see | What it roughly does | When to push it |
| --- | --- | --- |
| Weirdness, creativity, variety | How far the model strays from the most typical answer | Up for brainstorming, down for polishing |
| Style influence, prompt strength, guidance | How literally it follows your text | Up when it ignores you, down when results feel stiff |
| Audio influence, image influence | How closely it follows an uploaded reference | Up to keep a melody or silhouette, down to reinterpret |
| Seed (when shown) | The random starting point | Fix it to compare one change at a time |

Suno documents its creative sliders (Weirdness, from "safe" to "chaos," plus influence controls) in its help center; Meshy and Tripo expose options such as model choice, polycount targets and texture settings. Names and ranges change between releases, so check the tool's own help page.

#### Generate many, then choose

Because any single result is a sample from a range of possibilities, professionals treat generation as **batch-then-select**: make several candidates, pick the best one or two, then refine. Most tools already give you two or four variants per click for this reason. Your job shifts from "making" to "directing and choosing," which is a real skill: art directors, music producers and editors do exactly this.

#### Credits: the meter is running

Hosted generators run on expensive GPUs, so nearly all of them charge in **credits**: a monthly allowance on each plan, spent per generation. Typical patterns in December 2026:

- **Suno:** a free tier with a daily credit allowance, and paid plans with monthly credits plus a monthly *download* allowance for songs you want to use commercially (Section 7).
- **Meshy:** a free tier of 100 credits a month; paid plans from 1,000 credits a month. Different operations cost different amounts (an image-to-3D generation costs about 20 credits, texturing about 10 more, and some operations are free), per Meshy's own pricing docs.
- **Tripo:** a free tier with a small allowance and paid tiers with more credits, private models and commercial use.

Exact numbers move often; the point is that **every exploratory click has a cost**, so a little planning (Section 4) stretches a month's credits a long way. Failed generations are often refunded (Meshy says so explicitly), but a generation you simply don't like is not.

> [!TIP]
> **Log your runs.** Keep a plain text file or spreadsheet with date, tool, model, prompt, settings, credits spent and a one-word verdict. After a week you'll know which prompt patterns work for you, and if you ever need to show how a piece was made (for a copyright registration, a client, or a platform's disclosure form), you'll have the record.

> **Try It Yourself (3 mins):** Open the pricing page of one featured tool and write down three numbers: monthly credits on the free tier, the credit cost of the operation you'd use most, and how many of those operations the free tier allows. That number is your monthly experiment budget.

---

### 4. The Creative Loop: Intent, Prompt, Generate, Select, Edit, Finish

Most disappointing AI work skips the first and last steps of this loop. The middle (typing prompts and clicking Generate) is the easy part.

```mermaid
flowchart TD
    A["1. Intent: who, what, how it will be used"] --> B["2. Prompt + your own references"]
    B --> C["3. Generate many (a small batch)"]
    C --> D["4. Select the best 1-2"]
    D --> E["5. Edit in the tool (fix the 20%)"]
    E --> F["6. Finish in real tools (DAW, Blender, slicer)"]
    F --> G["7. Ship + log what you did"]
    D -- "nothing good: rethink" --> B
    E -- "needs a new take" --> C
```
*Figure 2. The creative loop. Most of the quality comes from the first and last boxes.*

#### 1. Intent

Before you type anything, answer four questions. **Who is it for?** **Where will it live?** (A phone game, a stream overlay, a shelf, a Spotify release.) **What are the hard constraints?** (Length, loopable, polycount, printable at 80 mm, must have no vocals.) **What does "good" mean?** (Kids can sing the chorus after one listen; the silhouette reads at 64 pixels tall.) Writing this down takes five minutes and saves hours of aimless generating.

#### 2. Prompt and references

A prompt is a creative brief, not a spell. Good prompts are specific about the things you care about and quiet about the things you don't. For music that means genre, tempo, instrumentation, mood, vocal type and structure; for 3D it means the object, proportions, materials, style and pose. **References** often beat words: your own sketch for image-to-3D, your own hummed melody as an audio upload, a photo you took for color. (The Pro Enough Guides to Sketching, Drawing & Painting and to Digital Photography are excellent ways to make better references, and references you made yourself also make the rights picture much simpler.)

#### 3. Generate many

Run a small batch: two to four generations per prompt variant, and change *one thing at a time* between batches so you learn what each change did. Resist the urge to rewrite the whole prompt after every disappointing result.

#### 4. Select

Listen and look critically, ideally away from the screen for a minute first. Compare against your intent card, not against "is this cool?" Keep notes on why the winners won. If nothing is good after three or four batches, the problem is usually upstream: vague intent or a prompt fighting itself ("minimal" and "highly detailed").

#### 5. Edit in the tool

Modern tools let you fix pieces without starting over: replace a song section or a single lyric line, extend a song, re-texture a model, remesh it to a lower polycount, auto-rig it. Use these before regenerating from scratch; they keep what's already good.

#### 6. Finish in real tools

This is where AI output becomes *your* work, technically and often legally. Music goes into a DAW to be trimmed, mixed, leveled and sometimes combined with real instruments. 3D models go into Blender to be scaled, cleaned, made watertight and exported properly. The generator gets you 70–90% of the way; finishing is the remaining 10–30% that makes it usable.

#### 7. Ship and log

Export in the right format, credit appropriately, fill in any platform disclosure honestly, and save your log and source files (the Pro Enough Guide to Git & GitHub covers versioning, including Git LFS for large binary assets).

> **Try It Yourself (10 mins):** Turn your card from Section 1 into a one-page brief with the four intent questions, three reference ideas (things you could make or photograph yourself), and a credit budget. You'll reuse this template in Part 5.

---

### 5. The Landscape in December 2026: Who Does What

This field is crowded and moves fast, so here's a map rather than a directory. We name tools only where they help orient you; inclusion is not endorsement, and every one of them changes plans and features regularly.

| Medium | Featured here | Also widely used (check current terms) | Finish it in |
| --- | --- | --- | --- |
| Songs with vocals, instrumentals | **Suno** | ElevenLabs Music; Udio (rebuilding as a licensed platform after its 2025 label settlement, with downloads restricted) | DAW: Audacity, GarageBand, REAPER |
| 3D models from text or images | **Meshy**, **Tripo** | Open-weight models such as Tencent's Hunyuan3D and Microsoft's TRELLIS (run locally, separate licenses) | Blender |
| Images, concept art, textures | (not featured) | Midjourney, Adobe Firefly, image models built into chat assistants | An image editor (GIMP, Krita, Photoshop) |
| Voice and sound effects | (not featured) | ElevenLabs and similar text-to-speech and text-to-sound-effects tools | DAW |
| Video clips | (not featured) | Runway, Google's Veo, and others | A video editor |

A few patterns hold across the whole field:

- **Hosted vs. local.** Hosted services (all three featured tools) run on the vendor's GPUs, charge credits and are governed by their terms of service. **Open-weight** models can run on your own GPU, cost nothing per generation and keep your data local, but need strong hardware and come with their own license terms, which sometimes restrict commercial use or certain regions. Read the model license before you build on it.
- **Plans decide rights.** For nearly every hosted tool, the free tier and the paid tier come with *different* ownership and commercial-use terms. That single fact causes more grief than any technical issue (Section 34).
- **Everything is converging on editing.** The headline features of late-2026 releases are about changing part of an output (one lyric, one section, one region of a mesh) rather than rolling the dice again.
- **Integrations are multiplying.** Plugins and connectors bring generators into DAWs, Blender, game engines and chat assistants. Convenient, but the same plan and credit rules apply wherever you click the button.

#### Where Suno, Meshy and Tripo fit

**Suno** generates complete songs (instrumental or with vocals) from a style description and optional lyrics, and has grown into an editing environment: section edits, stems, covers, personas, and a DAW-like Studio on its top plans. **Meshy** and **Tripo** both turn text or images into textured 3D models and add downstream steps such as remeshing, rigging, animation and print preparation. We feature two 3D tools on purpose: comparing them on the same brief (Section 21) is the best way to learn what "good" looks like in 3D.

> [!NOTE]
> **Not covered on purpose.** We don't teach image or video generators step by step. Their loop is the same as in Section 4, and their rights questions match Part 6. If you can run the loop with Suno and Meshy, you can run it anywhere.

> **Try It Yourself (5 mins):** For a medium you care about, find one hosted tool and one free or open alternative. For each, write down: free-tier allowance, whether free outputs can be used commercially, and the export format. You've just done the research most people skip.

---

### 6. Setting Up Your Studio (Free Tools First)

You'll need accounts for the generators and a small set of free finishing tools. Install these once and the rest of the guide is hands-on.

#### Accounts

Create accounts with **Suno**, **Meshy** and **Tripo**, each on its free tier. Use a password manager and turn on two-factor sign-in where offered. Read the plan comparison and the terms' sections on ownership and commercial use *before* you make anything you care about (it takes ten minutes, and you'll know which button to click later).

#### Finishing tools (all free to start)

| Tool | What for | Cost and platforms (December 2026) |
| --- | --- | --- |
| **Blender** 5.3 (or 5.2 LTS) | Cleanup, scale, UVs, baking, export, simple rendering | Free and open source; Windows, macOS, Linux |
| **Audacity** 4 | Trimming, fades, loudness, simple edits | Free and open source; Windows, macOS, Linux |
| **GarageBand** | Multitrack mixing with stems, loops, MIDI | Free on Mac, iPhone and iPad |
| **REAPER** | Full DAW for mixing and stems | 60-day full-featured evaluation; a discounted personal license costs about \$60 (check current pricing) |
| **A slicer** (PrusaSlicer, Bambu Studio, OrcaSlicer, Cura; PreForm or Chitubox-type tools for resin) | Turning a model into printer instructions | Free; usually matched to your printer |
| **Godot** 4.x | Trying a model inside a game engine | Free and open source |
| **A code editor and a browser** | The `<model-viewer>` launch page | Free |

Blender 5.3 (released November 2026) is the current regular release, and 5.2 is the current long-term-support (LTS) line; the steps in this guide work on either, and on recent 4.x versions. Audacity 4.0 (September 2026) was a major rebuild of the interface; if a menu path in a tutorial doesn't match, look for the same command name.

#### A project folder that will save you

Generators produce a lot of files with unhelpful names like `a8f3e2c1_final.glb`. Set up a folder structure on day one:

```text
mascot-launch/
├── brief.md                # intent, constraints, budget (Section 4)
├── log.csv                 # every generation: date, tool, model, prompt, credits, verdict
├── refs/                   # YOUR sketches, photos, hummed melodies
├── music/
│   ├── raw/                # downloads straight from Suno, never edited
│   ├── stems/
│   └── final/
├── 3d/
│   ├── raw/                # downloads straight from Meshy / Tripo, never edited
│   ├── blender/            # .blend working files
│   └── export/             # cleaned GLB for web, STL/3MF for print
└── web/                    # the launch page
```

Two rules: **never edit files in `raw/`** (so you can always go back), and **name files with what they are** (`pip_tripo_v2_quad.glb`, `theme_take3_chorus-fix.wav`). If you use Git, put large binaries in Git LFS or keep `raw/` out of the repository entirely.

#### The code in this guide

The guide's repository includes three small, optional scripts, all tested on Blender 5.3 and Python 3 in December 2026: `code/cleanup.py` (Blender cleanup and export, Section 22), `code/make_stand_in.py` (builds a deliberately flawed practice model so you can try cleanup without spending credits), and `code/make_loop.py` (turns an instrumental into a seamless loop, Section 11), plus `code/site/index.html`, the launch page from Section 32. You can do everything in the GUI instead; the scripts just make the steps repeatable.

To run a Blender script without opening the interface:

```bash
# macOS path shown; on Windows/Linux use the blender executable from your install
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup \
    --python code/make_stand_in.py -- out/pip_raw.glb
```

`-b` runs Blender in the background (no window), `--factory-startup` ignores your personal settings so results are repeatable, and everything after `--` is passed to the script.

> **Try It Yourself (10 mins):** Install Blender and one audio tool. Create the folder structure above for a project of your own. Then run the stand-in script and open `out/pip_raw.glb` in Blender (File > Import > glTF 2.0). Notice how huge and far from the origin it is. We'll fix that in Section 22.

---

## Part 2: Making Music with Suno

### 7. Suno in One Page: Models, Plans and Credits

**Suno** is a web and mobile app that generates full songs, with or without vocals, from a short description and optional lyrics, and then lets you edit, extend, split and remix them. It is the most widely used AI song generator and the one most of the music industry's AI policies are written around, which is why we feature it.

#### Models (December 2026)

In September 2026 Suno released its **v6** family and began retiring older models:

| Model | Who gets it | Character |
| --- | --- | --- |
| **v6** | Paid plans | The flagship: the most reliable, polished output |
| **v6-wild** | Paid plans | An exploratory variant: less predictable, more varied |
| **v6-mini** | Everyone, including Free | Faster and lighter; the free model |

Suno says v6 was developed with industry partners including Warner Music Group, BMG and Believe. Headline v6 features include editing one section of a song with a plain-language instruction ("change the chorus so it's sung by a gospel choir"), changing a single lyric word or line without regenerating the song, multi-source **mashups**, sampling and beat-building from a riff or isolated instrument, and creating from text, audio, images or video. The earlier v5.5 release (March 2026) added **Voices** (a model of *your own* voice), **Custom Models** trained on your uploads, and a taste-personalization feature.

#### Plans (December 2026, check suno.com/pricing)

| Plan | Price (monthly, or per month billed yearly) | Credits | Song downloads per month | Commercial use |
| --- | --- | --- | --- | --- |
| Free | \$0 | 50 per day | None listed | No (personal, non-commercial only) |
| Pro | about \$10, or \$8 yearly | 2,500 per month | 20 | Yes |
| Premier | about \$30, or \$24 yearly | 10,000 per month | 60 | Yes |
| Platinum | about \$120, or \$100 yearly | 15,000 per month | 120 | Yes |

Pro adds the v6 and v6-wild models, stem separation, Voices and Custom Models. Premier adds **Suno Studio** (a DAW-style multitrack editor), more stem-separation types, and adding vocals or instrumentals to existing songs. Platinum adds credits for images and video clips. The **download allowance** is new in late 2026 and matters: Suno's terms tie commercial use to songs you've downloaded through an approved channel within your plan's allotment, so a paid plan's 20 downloads a month is a real budget to plan around.

#### What "ownership" means on Suno

Suno's terms (effective September 2026) say that on paid plans Suno *assigns its rights in the output to you*, while free-tier output is limited to personal, non-commercial use. Upgrading later doesn't retroactively license songs made on Free. The terms also warn that Suno doesn't promise any copyright exists in an output, that similar outputs may be generated for other users, and that you must not remove watermarks or metadata Suno adds. Your own lyrics and uploads remain yours. Section 34 puts this in legal context; for now, the practical rule is: **if there's any chance you'll release or sell it, make it on a paid plan and download it within your allowance.**

> [!IMPORTANT]
> Plans, prices, model names, credit costs and download limits are a December 2026 snapshot taken from Suno's pricing and help pages. Suno changed several of them twice in 2026. Check the current pricing page and terms before you subscribe or release anything.

#### Credits in practice

Each generation spends credits, and the Create button shows the cost before you click. A generation usually returns two candidate songs. Free credits refresh daily; paid credits refresh monthly and don't roll over, while add-on credits you buy stay in your account. The cheapest way to spend credits well is to plan the song on paper (Sections 8–10) before you generate anything.

> **Try It Yourself (5 mins):** Sign in on the free tier, switch to Simple mode and generate one song from a single sentence describing a song you'd actually listen to. Then read the account page: how many credits did that cost, and how many do you have left today?

---

### 8. Song Structure 101 (for People Who Don't Read Music)

You can't direct a song if you can't name its parts. The good news: most popular songs are built from the same handful of pieces, and you can learn to hear them in an afternoon.

#### The building blocks

- **Intro:** sets the mood, often instrumental, often 4 or 8 bars.
- **Verse:** tells the story. Melody repeats from verse to verse; *lyrics change*.
- **Pre-chorus:** a short ramp that builds tension toward the chorus.
- **Chorus:** the emotional center and the **hook**, the part people remember. Melody *and* lyrics repeat.
- **Bridge:** a contrast section (new chords, new angle) before the last chorus.
- **Outro:** how it ends: fade, hard stop, or a final hook.
- **Instrumental break / solo / drop:** a section where an instrument or the beat takes the lead.

A **bar** (or measure) is a group of beats, almost always four in pop music (that's **4/4** time). **BPM** (beats per minute) is the tempo: 70–90 feels relaxed, 100–120 walks along, 120–130 is dance tempo, 140+ is energetic. At 100 BPM one bar of 4/4 lasts 2.4 seconds, which is handy when you need a song or loop of an exact length.

![Timeline of a pop song: Intro, Verse 1, Pre, Chorus, Verse 2, Pre, Chorus, Bridge, Chorus, Outro, with bar counts, a red energy line rising at each chorus, and a time axis](figures/fig02_song_structure.svg)

*Figure 3. A common pop structure. Energy rises into each chorus and dips in the bridge so the last chorus hits harder.*

#### Why structure matters for AI

Generators learned from millions of songs that follow these patterns, so they're very good at producing *a* verse-chorus song. Where they struggle is following *your* structure exactly: a chorus that comes in too early, a bridge that never arrives, a song that ends mid-phrase. Naming the sections in your lyrics (Section 10) and keeping the arrangement conventional gives the model the best chance of following it. When you want something unusual, generate a conventional version first and then edit sections (Section 12).

#### Keys, chords and "the vibe"

You don't need theory, but three words help prompts land. **Major** keys tend to sound bright or happy, **minor** keys darker or wistful. **Chord progressions** are the repeating harmony under a section; you'll hear the same four chords under many hits. **Dynamics** are loud vs. soft. Prompts like "minor key, sparse verses, big major-key chorus" are specific in exactly the way a producer would be.

> **Try It Yourself (10 mins):** Pick a song you know well. With a timer running, write down when each section starts (Intro 0:00, Verse 0:12…). Count how many times the chorus appears and how long the bridge is. Now you have a structure template you can borrow for your own lyrics. Structure isn't copyrightable; melodies and lyrics are.

---

### 9. Prompting the Style Field

In Suno's **Custom** mode you get separate boxes for **Styles** (what it sounds like), **Lyrics** (the words and structure, Section 10), and a song title, plus an **Exclude** box and creative sliders. Simple mode takes one description and writes lyrics for you; Custom mode is where you take control.

#### A style prompt that works

Think like a producer writing a note to a session band. Cover, roughly in this order:

1. **Genre and sub-genre:** "indie folk," "synthwave," "lo-fi hip-hop," "chiptune."
2. **Era or production feel:** "1980s," "modern," "warm analog," "bedroom pop."
3. **Tempo:** "92 BPM," or words like "mid-tempo."
4. **Key instruments:** "fingerpicked acoustic guitar, soft brushed drums, glockenspiel."
5. **Mood:** "hopeful," "cozy," "bittersweet," "triumphant."
6. **Vocals:** "warm female vocal," "male baritone," "duet," "children's choir," or "instrumental."

```text
Styles:  cozy indie folk, 96 BPM, fingerpicked acoustic guitar, glockenspiel,
         soft brushed drums, upright bass, warm female vocal, hopeful, gentle build
Exclude: electric guitar, autotune, heavy reverb
```

Keep it to one or two short lines. Comma-separated descriptors work better than sentences. Put things you *don't* want in **Exclude** rather than writing "no electric guitar" in the style box (mentioning a word can pull it in).

#### Never prompt with artist names

Don't write "in the style of" a real artist or name a real song. Suno blocks direct artist-likeness prompts anyway, and describing the *ingredients* (genre, era, instruments, vocal character) gets you closer to what you actually want while keeping you on the right side of both the terms and basic respect for working musicians (Section 36). "Breathy alto, close-miked, intimate, 1970s singer-songwriter production" says more than a name would.

#### The sliders

Suno's help center documents **Weirdness** (from "safe" to "chaos," with 50% as the expected baseline) along with influence controls for how strongly it follows your style text and any uploaded audio. Start at defaults. Turn Weirdness up when results feel bland and you're exploring; turn it down when you've found a direction and want reliable takes. Change one slider at a time and log it.

#### Iterating on style

When a result is close, change one descriptor and regenerate. Common fixes:

| Problem | Try |
| --- | --- |
| Too busy, cluttered | Fewer instruments; add "sparse," "minimal arrangement" |
| Wrong energy | Name the tempo in BPM; add "laid-back" or "driving" |
| Vocals buried | "upfront vocals," "clear lead vocal," "dry vocal" |
| Generic | Add an era, a production texture or one unusual instrument |
| Wrong genre creeping in | Put the unwanted genre or instrument in Exclude |

> **Try It Yourself (10 mins):** Write one style prompt with all six ingredients. Generate one batch. Then change *only* the tempo and generate again. Listen back to back. That single-variable habit is the whole secret of prompt iteration.

---

### 10. Writing Your Own Lyrics (and Using Section Tags)

Let the AI write lyrics and you'll get rhymes like "night / light / fight / right" forever. Writing your own is the single biggest upgrade you can make, and it's also where your *human authorship* lives (Section 34). Suno's help center confirms you keep ownership of original lyrics you enter, on any plan.

#### Section tags

In the Lyrics box, label each section on its own line in square brackets. These tags are a convention the community and Suno's own examples use; Suno hasn't published an official complete list, and the model treats tags as strong suggestions rather than commands.

```text
[Intro]

[Verse 1]
Morning mist on the garden wall
Copper footsteps down the hall
Little light that the night forgot
Ticking softly in a flowerpot

[Pre-Chorus]
Hold it high, hold it high

[Chorus]
Carry the lantern, carry it home
Through the moss and the old grey stone
Nobody's lost if the light is shown
Carry the lantern home

[Verse 2]
...

[Bridge]
...

[Chorus]
...

[Outro]
```

Reliable tags in practice: `[Intro]`, `[Verse]` (or `[Verse 1]`), `[Pre-Chorus]`, `[Chorus]`, `[Bridge]`, `[Outro]`, `[Instrumental]` or `[Instrumental Break]`, and `[End]`. Short descriptors inside a tag (`[Chorus: big, choir joins]`, `[Bridge: whispered]`) often help but aren't guaranteed. Put one tag per line, keep descriptors to a few words, and put genre and instruments in the Styles box, not the lyrics.

#### Writing singable lines

- **Count syllables.** Lines that should share a melody need similar syllable counts (the verse above sits at 7–8 per line). Uneven lines force the model to cram or stretch words, which is where mangling starts.
- **Use open vowels on long notes.** "home," "high," "go" sing better than "lists" or "strengths."
- **Rhyme loosely.** Near rhymes (home / stone / shown) sound natural; forced perfect rhymes sound like greeting cards.
- **Repeat the hook.** The chorus title line should appear at least twice per chorus.
- **Spell for sound.** If the model keeps mispronouncing a word, spell it phonetically or swap it for a simpler one. Write numbers as words.
- **Short songs need short lyrics.** Two verses, a chorus and a bridge is plenty for a two-to-three-minute song. Walls of text get rushed.

#### Instrumentals with lyrics-box structure

For an instrumental you can still guide the arrangement by using tags with no words under them (`[Intro]`, `[Main Theme]`, `[Breakdown]`, `[Outro]`) and turning on the instrumental option. Section 11 covers loops.

> [!TIP]
> **Read it out loud, then sing it badly.** If you can't sing your lyric to yourself at the intended tempo, the model can't either. Fix the line before you spend credits on it.

> **Try It Yourself (15 mins):** Write a 4-line verse and a 4-line chorus about something on your desk. Count syllables and make each pair of lines match within one syllable. Tag the sections, generate one batch with a style prompt from Section 9, and note which words came out wrong.

---

### 11. Instrumentals, Loops and Game Music

Games, streams, podcasts and web pages usually want music *without* vocals, and often music that can **loop** forever without an audible seam. Generators can get you most of the way; the last step is a quick edit.

#### Prompting for background music

Background music should support, not compete. Ask for it explicitly:

```text
Styles: cozy chiptune and acoustic hybrid, 100 BPM, soft square-wave lead,
        plucked nylon guitar, light shaker, warm and curious, steady, loopable,
        no big build, instrumental
```

Words like "steady," "consistent energy" and "no big build" discourage the dramatic intros and endings that make looping hard. Use the instrumental option rather than writing "instrumental" alone.

#### Turning a take into a seamless loop

A loop that "clicks" or "jumps" at the restart has two possible problems: the cut isn't on a bar line, so the rhythm stumbles, or the waveform jumps from one value to a very different one, which you hear as a click.

![Two waveforms: on the left a hard cut at the loop seam produces a sudden step circled in red; on the right the end crossfades smoothly into the start](figures/fig08_loop_seam.svg)

*Figure 4. A hard cut at the loop point clicks; a short crossfade of the material that would have come next into the start hides the seam.*

The fix, by hand in any DAW or Audacity:

1. **Find the tempo** (from your prompt, or tap along with a tap-tempo tool).
2. **Pick a start point** on the downbeat of a bar after the intro, and an end point exactly N bars later. At 100 BPM, 4 bars is 9.6 seconds; 8 bars is 19.2.
3. **Crossfade**: take the few milliseconds right *after* your end point and fade them into the start, so the loop's first moments already contain what would have played next.
4. **Test** by looping playback for a minute with your eyes closed.

The guide's `code/make_loop.py` does steps 2–3 for a WAV file, given the BPM and bar count:

```bash
uv run --with numpy python code/make_loop.py --demo out/demo.wav     # make a practice file
uv run --with numpy python code/make_loop.py out/demo.wav out/demo_loop.wav --bpm 100 --bars 4
```
```text
wrote demo out/demo.wav (10.3 s)
loop: 4 bars at 100 BPM = 9.600 s, fade 40 ms
seam jump before: 0.0138   after: 0.0022
wrote out/demo_loop.wav
```

The "seam jump" is the size of the step between the last and first samples; smaller is smoother. On a real track, start your selection after the intro (trim it first in Audacity), because the script loops from the beginning of the file.

#### Game engine notes

Export loops as **OGG Vorbis** or **WAV** for game engines; most engines have a "loop" checkbox on the imported audio. Godot, for example, lets you set loop mode and loop points on an imported audio file. Keep a non-looping "stinger" (a two-second flourish) from the same session for level-complete moments.

> **Try It Yourself (10 mins):** Run the demo commands above, then open `out/demo.wav` and `out/demo_loop.wav` in Audacity, set each to loop playback, and listen at the seam: the first file stumbles off the beat when it restarts; the loop doesn't. No credits required.

---

### 12. Editing a Song: Extend, Cover, Remaster, Section Edits, Personas and Stems

The single most important Suno skill in 2026 is **not regenerating**. When a take is 80% right, edit the 20%.

```mermaid
flowchart LR
    A["A take that's close"] --> B{"What's wrong?"}
    B -- "One word or line" --> C["Edit lyrics / single-line edit"]
    B -- "One section" --> D["Section edit / replace section"]
    B -- "Too short" --> E["Extend from a point"]
    B -- "Right song, wrong style" --> F["Cover with a new style"]
    B -- "Sounds thin or dated" --> G["Remaster"]
    B -- "Mix balance" --> H["Get stems, mix in a DAW"]
    B -- "Nothing salvageable" --> I["New batch, change one variable"]
```
*Figure 5. Pick the smallest edit that fixes the problem.*

#### The tools, in plain terms

- **Edit lyrics / single-line edits:** change a word or line and re-render just that part. Great for mangled words.
- **Section edits (v6):** describe a change to one section in plain language and keep the rest of the song.
- **Extend:** continue a song from a chosen point, optionally with new lyrics and section tags. Use it to add a bridge or a proper ending.
- **Cover:** re-perform the song (its melody and structure) in a different style. Great for making an acoustic version of an upbeat theme, or a lullaby version for a game's ending.
- **Remaster:** re-render a song with a newer model for cleaner sound, with control over how far it may drift from the original.
- **Personas:** capture the vocal character and style of one of *your* songs and reuse it on new songs, so a project's songs sound like the same "artist."
- **Stems:** split a finished song into separate tracks (vocals, drums, bass, other instruments; Suno's product page says up to 12 parts on its most detailed split) to mix elsewhere.
- **Add vocals / add instrumental (Premier):** build a song around your own upload.
- **Mashups and sampling (v6):** combine elements of several sources, or isolate a riff and build on it. Only use sources you have the rights to.

Which features sit on which plan changes often; the pricing page lists them per tier.

#### Uploading your own audio

You can upload audio (your own playing, singing or a hummed melody) and build from it. This is one of the best ways to make the result *yours*: your melody, your chords, the AI as the band. Suno's terms require that you have the rights to anything you upload, and it screens uploads for unauthorized material. Don't upload other people's recordings.

> [!CAUTION]
> **Voices are for your own voice.** Suno's terms say a Voice model must be of *your* voice, and forbid creating one from someone else's recordings. Cloning a friend, a celebrity or a client's voice without consent is off limits on the platform, and in many places also a legal problem (Section 36).

> **Try It Yourself (15 mins):** Take a song from Section 10 with one wrong word. Fix it with a lyric edit rather than regenerating. Then try one Cover in a contrasting style ("solo piano ballad" or "chiptune"). Compare the credit cost of the edit vs. a fresh batch.

---

### 13. Finishing in a DAW: Export, Stems, Mixing and Loudness

A generated song can sound great on laptop speakers and still need work before it goes on a stream, into a game or onto a release. A **DAW** (digital audio workstation) is where that happens. Audacity 4 is enough for trimming and loudness; GarageBand or REAPER is better once you have stems.

#### Export the best source you can

Download within your plan's allowance, choosing **WAV** where your plan offers it (lossless) over MP3. If you'll mix, download **stems** too. Keep the originals in `music/raw/` and never overwrite them.

#### A 20-minute finishing pass

1. **Trim and fade.** Remove dead air at the start, and replace an abrupt AI ending with a fade or a clean cut on a downbeat.
2. **Fix the arrangement.** Cut a chorus that repeats one time too many, or copy a better chorus over a weaker one (the song's tempo makes bar-aligned edits easy; zoom in and cut at a beat).
3. **Balance with stems.** Bring the vocal up 1–2 dB if it's buried; turn down a busy hi-hat; remove an instrument that clashes. Small moves.
4. **Clean up.** A high-pass filter around 30–40 Hz on the full mix removes rumble you can't hear but your speakers waste energy on. A gentle de-esser tames harsh "s" sounds common in generated vocals.
5. **Add your own part.** Even one real instrument, a harmony you sing or a shaker you recorded on your phone makes the track sound less "generated" and adds human authorship.
6. **Set loudness** (below), then **export** a WAV master and whatever compressed formats you need.

#### Loudness in one paragraph

Streaming services play everything at a similar level using **loudness normalization**, measured in **LUFS** (loudness units relative to full scale). Spotify's default normalization target is about −14 LUFS integrated, and it recommends keeping true peaks below about −1 dBTP so encoding doesn't distort. If your master is much louder, the service turns it down and you've only squashed your dynamics for nothing. For game and web audio, aim lower than music releases (−16 to −20 LUFS is common for background music) so it sits under dialogue and sound effects. Audacity's **Loudness Normalization** effect and REAPER's loudness meter both measure and set LUFS.

#### A quick note on Suno Studio

Premier subscribers get **Suno Studio**, a multitrack editor inside Suno that understands stems and generation. It's convenient for editing *with* the generator; a traditional DAW is still where you add your own recordings, use plugins, and keep a project that doesn't depend on a subscription.

> [!TIP]
> **Check on bad speakers.** Before you call it done, listen on phone speakers and cheap earbuds. Generated mixes often have a harsh upper-midrange that only shows up there; a gentle cut around 2–5 kHz on the vocal or full mix usually helps.

> **Try It Yourself (15 mins):** Import a song (yours or the demo loop) into Audacity. Trim the start, add a 3-second fade-out, run Loudness Normalization to −14 LUFS, and export as WAV. Then do it again at −18 LUFS and compare: which would you want under game dialogue?

---

## Part 3: Making 3D Models with Meshy and Tripo

### 14. 3D Basics Every Generator User Needs

AI 3D tools hide a lot of complexity behind a Generate button, and that's fine until you try to print, animate or put the model in a game. Then the words below start appearing in error messages. Learn them once.

#### A mesh is three lists

Almost every 3D model you'll download is a **polygon mesh**: a list of **vertices** (points in 3D space), **edges** (lines between two vertices) and **faces** (flat polygons bounded by edges, usually triangles or four-sided **quads**). Every face has a **normal**, a direction that says which side is "outside." Renderers use normals for lighting; slicers and game engines use them to decide inside from outside.

![Left: a small mesh with labeled vertex, edge, face and a red normal arrow. Right: the same square patch as four quads or eight triangles](figures/fig03_mesh_anatomy.svg)

*Figure 6. Vertices, edges, faces and normals, plus the difference between quad and triangle topology.*

#### Polycount and topology

**Polycount** is how many faces a model has. More faces means smoother curves and finer detail, but bigger files and slower games. Rough ballparks (not rules): a few hundred to a few thousand faces for a mobile-game prop, roughly 5,000–30,000 for a game character, hundreds of thousands or more for a print or a close-up render. Raw AI outputs often have far more faces than you need, in a dense, uneven triangle soup.

**Topology** is *how* those faces are arranged. Clean topology has evenly sized quads that flow along the form (around eyes, along limbs), which deforms nicely when animated and is easy to edit. AI generators historically produced messy triangle topology; in 2026 both Meshy (Smart Topology models) and Tripo (its P-series "smart mesh" models) offer cleaner, lower-poly output aimed at games. **Remeshing** or **retopology** rebuilds a mesh's faces into a cleaner layout at a target polycount.

![Three outlines of a circle built from 6, 12 and 48 segments, labeled low poly, medium and high poly](figures/fig04_polycount.svg)

*Figure 7. Polycount decides how smooth a silhouette can be. Spend faces where the silhouette needs them.*

#### Watertight, manifold, and why printers care

A mesh is **watertight** (or **manifold**) when it encloses a volume with no gaps: every edge is shared by exactly two faces and all normals point outward. Games and renderers tolerate holes and stray faces; **3D printers don't**, because a slicer has to know what's solid. Common defects: holes (open **boundary edges**), internal faces, edges shared by three or more faces, flipped normals, and **loose geometry** (stray vertices or tiny floating bits). Section 22 shows how to find and fix them.

#### Scale, units and origin

Blender's default unit is the meter; slicers assume **millimeters**; game engines usually treat 1 unit as 1 meter. AI tools generally export at an arbitrary size, so a "palm-sized robot" may import as 2 units tall or 74. The **origin** (pivot point) is the point the model rotates and sits around; for a character you usually want it at the bottom center so it stands on the floor. **Applying transforms** bakes an object's scale and rotation into its vertices, which avoids surprises in every downstream tool.

#### UVs

To wrap a 2D texture image around a 3D surface, each face needs **UV coordinates**: a mapping from the surface to the image, like the flattened cardboard of an unfolded box. The cuts where the surface is opened up are **seams**; visible texture seams are a common AI artifact (Section 37).

![A colored cube with a red seam unfolds into a cross of six squares inside the UV square from (0,0) to (1,1)](figures/fig09_uv_unwrap.svg)

*Figure 8. UV unwrapping flattens the surface so a 2D image can be painted onto it.*

> **Try It Yourself (10 mins):** In Blender, add a UV sphere (Add > Mesh > UV Sphere). Turn on the Statistics overlay (Overlays menu > Statistics) to see the face count. In the "Adjust Last Operation" panel, change Segments from 32 to 8 and watch the silhouette and face count change. Then tab into Edit Mode and use Mesh > Normals > Flip to see what an inside-out face looks like with Face Orientation overlay on (in Blender 4.4 and 5.x, normal outward faces stay uncolored and only flipped inward faces turn red; older versions tinted outward faces blue).

---

### 15. Materials and PBR Textures in Plain English

A model's shape is only half of how it looks. The other half is its **material**: how its surface responds to light. AI 3D tools generate materials as a set of **texture maps** following the **PBR** (physically based rendering) convention, which every modern engine and Blender understand.

#### The maps you'll meet

![Four square texture swatches labeled base color, roughness, metallic and normal, with notes on what each encodes](figures/fig05_pbr_maps.svg)

*Figure 9. A PBR material is several images sharing one UV layout; the renderer combines them per pixel.*

| Map | What it stores | Looks like |
| --- | --- | --- |
| **Base color** (albedo) | The surface's color with no lighting or shadows baked in | A flat, evenly lit paint job |
| **Roughness** | How rough (matte) vs. smooth (glossy) the surface is | Grayscale: black glossy, white matte |
| **Metallic** | Whether a spot is metal or not | Mostly pure black or pure white |
| **Normal** | Fake small bumps and dents that catch light without extra polygons | Purple-blue image |
| **Ambient occlusion** (AO), sometimes | Soft contact shadows in crevices | Grayscale, mostly white |
| **Emission**, sometimes | Parts that glow | Black except the glowing bits |

Engines often pack roughness, metallic and AO into the color channels of one image to save memory; GLB files usually store them that way.

#### Baked lighting: the classic AI texture problem

Generators often learn from images that contain lighting, so the base color can come out with **baked-in highlights and shadows**: a bright spot on top, dark undersides. In a real engine with real lights, that looks wrong, because the shadows don't move. Both featured tools have improved PBR output, and Meshy's texturing can be told to generate PBR maps; still, check the base color in an unlit view (Blender's Solid view with Texture color, or a "flat" or "unlit" mode in your engine). If shadows are painted on, regenerate the texture with PBR enabled, or paint them out.

#### Texture resolution

Textures are usually square powers of two: 1024 (1K), 2048 (2K), 4096 (4K), sometimes 8K. 2K is plenty for most game characters and web models; 4K+ is for close-up renders. Every doubling quadruples memory. For a print, textures don't matter at all unless you print in full color (Section 23).

> **Try It Yourself (10 mins):** Download any free PBR material from a site that publishes under a public-domain-style license (Poly Haven is a good one; pick the OpenGL `nor_gl` normal map if both OpenGL and DirectX are included, since Blender uses OpenGL). In Blender, use Shading > Add > Texture > Image Texture for each map and connect them to the Principled BSDF's Base Color (keep Color Space on **sRGB**), Roughness, Metallic and Normal (via a Normal Map node)—setting **Color Space to Non-Color** on Roughness, Metallic and Normal so Blender doesn't apply color gamma correction to data maps. Swap the roughness image for pure white and see what changes.

---

### 16. Text-to-3D vs. Image-to-3D vs. Multi-View

AI 3D tools accept three kinds of input. Picking the right one matters more than any prompt trick.

#### Text-to-3D

You describe the object; the tool imagines it. Best for **exploration** and generic props ("a wooden treasure chest with iron bands"). Weakest at specific characters, because "round robot with a lantern" has a million valid answers. Many tools generate an image from your text first and then lift that image to 3D, so text-to-3D is often image-to-3D with an extra step you don't control.

#### Image-to-3D

You give a picture; the tool builds the 3D shape and texture that match it. Best for **specific designs**, especially a character you've already drawn. The image is your design document, which makes the result far more predictable. It also strengthens your authorship and rights position when the image is your own art.

What makes a good input image:

- **One subject**, fully in frame, not cropped at the feet or ears.
- **A plain, contrasting background** (or a transparent one).
- **A neutral pose** for characters you'll rig: a T-pose or A-pose, arms away from the body, legs slightly apart. A dramatic pose bakes the drama into the mesh.
- **A three-quarter or front view** with even, soft lighting and no hard cast shadows.
- **Clear silhouettes**: thin parts (antennae, staffs, tails) thick enough to survive.

#### Multi-view

You provide several views of the same object (commonly front, side and back, up to four in Meshy's case). The tool no longer has to guess the back of your character, which is where single-image results most often go wrong. Multi-view is on paid tiers for Meshy. Character **turnaround sheets** (the same character drawn from the front, side and back at the same scale) are exactly the right input; artists have made them for animation for decades.

```mermaid
flowchart TD
    A["Your sketch or turnaround sheet"] --> B["Clean it up: plain background, neutral pose"]
    B --> C{"How many views?"}
    C -- "one" --> D["Image-to-3D"]
    C -- "2-4" --> E["Multi-view to 3D"]
    D --> F["Preview mesh: check shape"]
    E --> F
    F -- "shape wrong" --> B
    F -- "shape right" --> G["Texture (PBR on)"]
    G --> H["Remesh / rig / export"]
```
*Figure 10. An image-led 3D workflow. Fix the input image before spending credits on texture.*

#### Check geometry before paying for texture

Most tools let you generate the untextured shape first and texture it as a second step (Meshy's API calls these **preview** and **refine**). Judge the silhouette, proportions and thin parts on the gray model. Texture is cheaper to redo than geometry, and a great texture on a bad shape is wasted credits.

> [!TIP]
> **Your own art is the best input.** A rough marker sketch you scanned with your phone beats a polished image from a generator you don't have rights to. The Pro Enough Guide to Sketching, Drawing & Painting covers turnaround sheets and clean line work; the Digital Photography guide covers shooting an object on a plain background with soft light.

> **Try It Yourself (15 mins):** Draw a simple object or character in front and side views on paper. Photograph it in daylight on a white sheet, crop it, and save both views. Don't generate yet; you'll use these in the next two sections.

---

### 17. Meshy: Models, Workflow, Features and Plans

**Meshy** is a web app (with an API and plugins) for text-to-3D, image-to-3D and multi-view-to-3D, plus texturing, remeshing, rigging, animation and 3D-print preparation.

#### Models (December 2026)

Meshy names its models by version and job; the lineup changed every month or two in 2026:

| Model | Job |
| --- | --- |
| **Meshy 7.5**, 7.1, 6 | General image-to-3D geometry (7.5 is the newest; 7.1 added Standard, Ultra 2K and Ultra 4K geometry detail levels, Ultra on paid plans) |
| **Meshy 6 Lite** | Faster, cheaper drafts |
| **Meshy T2.5** (Smart Topology) | Cleaner, game-ready low-poly meshes, up to about 30,000 faces |
| **Meshy 7** texture, **N1** texture | PBR texturing up to 8K; N1 for stylized low-poly game assets |

Meshy 7.5 also offers an "Add Low-Poly" option that returns a high-poly mesh and an optimized low-poly mesh with the detail baked into a normal map.

#### The typical workflow

1. **Choose input:** text, one image, or multiple views (paid).
2. **Choose a model** for your purpose: a hero render or print favors a detailed model; a game character you'll rig favors Smart Topology with a polycount target.
3. **Generate** and inspect the gray mesh in the viewer.
4. **Texture**, with PBR on, at the resolution you need.
5. **Post-process:** remesh to a target polycount (quads or triangles), auto-rig a humanoid or creature, apply animations from the library, or run print tools (thin-wall thickening, splitting into parts with connector joints, multicolor processing).
6. **Download** in your format: GLB, FBX, OBJ, STL, USDZ, BLEND and 3MF are offered.

#### Plans and credits (December 2026, check meshy.ai/pricing)

| Plan | Price (monthly) | Credits per month | License on outputs |
| --- | --- | --- | --- |
| Free | \$0 | 100 | **CC BY 4.0**: Meshy owns free-tier outputs and licenses them to you under CC BY 4.0 (commercial use allowed *with attribution*) |
| Pro | about \$20 | 1,000 | Private, customer-owned, full commercial use |
| Premium | about \$40 | 3,000 | Same |
| Ultra | about \$100 | 8,000 | Same |
| Studio, Enterprise | team pricing | shared or custom | Same |

From Meshy's own credit table: image-to-3D generation costs about 20 credits on the main models (10 on 6 Lite, 25 at Ultra detail), Smart Topology about 15, texturing about 10 more (15 at 8K), a model edit about 20, and remeshing and rigging cost nothing extra. The Free plan has real limits: downloads are restricted to a small number of Meshy 6 Lite models per month, and multi-view, remesh and API access require a paid plan. Failed generations aren't charged.

> [!NOTE]
> **Free-tier CC BY 4.0 means attribution.** If you use a free-tier Meshy model in a public project, credit it the way the CC BY 4.0 license requires (for example "3D model generated with Meshy, licensed CC BY 4.0") and check Meshy's current terms for its preferred wording. Paid-plan outputs don't carry that requirement.

#### The API, in one line

Meshy documents a REST API (paid plans) at docs.meshy.ai: you `POST` a task to an endpoint such as `https://api.meshy.ai/openapi/v2/text-to-3d` with a Bearer API key, then poll the task until it succeeds and download the files from the returned URLs. The request fields were changing in late 2026 (an older two-step `mode` field is scheduled for removal in 2027), so copy examples from the current docs rather than from blog posts.

> **Try It Yourself (15 mins):** On Meshy's free tier, run your front-view drawing from Section 16 through image-to-3D with the cheapest model. Inspect the gray mesh: is the silhouette right? Are thin parts intact? What did it guess for the back? Write down the credit cost.

---

### 18. Tripo: Models, Workflow, Features and Plans

**Tripo** (Tripo AI, with its web app **Tripo Studio**, an API and plugins) covers the same ground: text, image and multi-view input; texturing; segmentation into parts; retopology; auto-rigging and animation; and export for games, AR and printing.

#### Models (December 2026)

Tripo splits its models into two families. The **H** series aims at high-fidelity detail (H3.1 shipped in March 2026, and Tripo previewed a newer high-detail model in November 2026). The **P** series ("smart mesh") aims at production-friendly topology: Smart Mesh P1.0 arrived in March 2026 and **P2.0** in September 2026, which Tripo describes as generating quad-dominant meshes natively (up to about 25,000 quad faces or 50,000 triangles), producing several variants per prompt, and adding **Mesh Edit** to regenerate a selected part of a model. Older v3.x models remain available in some places. As with Meshy, expect the names to have changed by the time you read this.

#### The typical workflow

1. **Input:** text, one image or multiple views.
2. **Pick a model:** detail (H series) for renders and prints, smart mesh (P series) for game and animation work.
3. **Generate, inspect, regenerate parts** with Mesh Edit if one region is wrong.
4. **Texture** and check it in the viewer.
5. **Post-process:** segment into parts, retopologize, auto-rig (Tripo supports bipeds and quadrupeds) and apply animations.
6. **Export:** Tripo's documentation lists GLB/glTF, FBX, OBJ, STL, 3MF and USD-family formats. Tripo's own guidance is that FBX is the format that reliably carries skeletons, weights and animation; GLB is the web choice; STL and 3MF are for printing.

Tripo also offers DCC plugins (bridges into Blender, Maya, Unity and Unreal) so you can send models straight into your tool.

#### Plans and rights (check tripo3d.ai's pricing page and terms)

Tripo offers a free tier with a modest monthly credit allowance and one task at a time, plus paid tiers (entry plans in roughly the \$15–20 a month range in late 2026, higher tiers for heavier use and teams). The rights picture is the part to read carefully:

- **Paid plans:** models are private, commercial use is included, and Tripo states it does not use paid users' inputs and outputs as training data.
- **Free plan:** models are **public** in Tripo's community. Tripo's pricing and marketing pages have described free outputs as CC BY 4.0, while its terms of service reserve broad rights over free users' inputs and outputs to Tripo. When a company's terms and its marketing disagree, the terms usually control. The conservative approach: **treat free-tier Tripo outputs as personal and experimental**, and generate anything you'll ship on a paid plan.

> [!WARNING]
> **Public by default.** On free tiers (Tripo explicitly, and community galleries on other tools) what you upload and generate may be visible to others. Don't upload unreleased client art, photos of people, or anything confidential to a free tier.

#### The API, in one line

Tripo documents a task-based REST API at its developer platform: you create a task (text-to-model, image-to-model and so on) with an API key and poll it until the model is ready. Use the official docs and official SDK examples; the endpoint details changed with each model family.

> **Try It Yourself (15 mins):** Run the *same* front-view drawing through Tripo's free tier. Don't judge yet: save screenshots from the same three angles you used for Meshy (front, side, back) into one folder. Section 21 turns this into a fair comparison.

---

### 19. Topology, Remeshing, Rigging and Animation

A generated model that looks great in a turntable viewer can still be useless for animation. This section is about making a model **move**.

#### Remeshing for purpose

Both tools offer remeshing to a target polycount, as triangles or quads. Choose the target by destination:

| Destination | Typical target | Notes |
| --- | --- | --- |
| Web viewer, AR | 10,000–50,000 triangles | Keep the GLB file small (a few MB) so phones load it fast |
| Game character (PC/console) | 10,000–30,000 | Quads if you'll edit; engines triangulate anyway |
| Mobile game character | 2,000–10,000 | Let a baked normal map carry the detail |
| 3D print | No hard limit | Keep detail; slicers handle millions of triangles, but files over a few hundred MB get sluggish |

**Baking** detail from a high-poly mesh into a **normal map** for a low-poly mesh gives you the look of a detailed model at game-friendly cost. Meshy 7.5's low-poly option does this for you; Blender can do it by hand (Section 22).

#### Rigging in plain English

A **rig** is a **skeleton** (a hierarchy of **bones**: hips, spine, arms, head) plus **skin weights** that say how much each vertex follows each bone. Animation then just moves bones over time. Both featured tools offer **auto-rigging**: you mark or confirm joint positions and the tool fits a skeleton and paints weights. It works best on:

- Humanoids and four-legged creatures in a neutral pose (T or A pose).
- Clear gaps between arms and body, and between legs.
- Reasonable topology (rig the remeshed version, not a three-million-triangle raw mesh).

It struggles with props attached to hands (a lantern fused into a fist), long flowing parts (capes, tails, hair) and non-standard bodies (a ball with stubby feet). For those, rig in Blender, or keep accessories as separate objects parented to a hand bone.

#### Animation

Once rigged, you can apply clips from the tools' **animation libraries** (walks, runs, idles, waves; Meshy's free plan includes a small library and paid plans a much larger one) or generate motion from text where offered. Export rigged and animated characters as **FBX** (the most widely supported for skeletons) or **GLB** (great for the web and Godot). For game engines, export each clip separately or as named actions, and check that the engine recognizes the skeleton.

> [!TIP]
> **Pose is a design decision.** If you want the mascot standing heroically on a shelf as a print, generate that pose. If you want it to walk around a game, generate it in a T-pose and animate it. Trying to un-pose a dramatic generated character is usually harder than generating twice.

> **Try It Yourself (10 mins, no credits):** In Blender, add a Human (Meta-Rig) armature via Add > Armature (enable the free "Rigify" add-on first in Preferences > Add-ons). Enter Pose Mode and rotate an arm bone. That's what an auto-rigger builds for you, fitted to your mesh.

---

### 20. File Formats: GLB, FBX, OBJ, STL, 3MF, USDZ

You'll be asked "which format?" every time you download. Here's the whole answer on one page.

| Format | Stores | Best for | Watch out for |
| --- | --- | --- | --- |
| **GLB** (binary glTF 2.0) | Mesh, PBR materials, textures, rigs, animation, all in one file | The web (`<model-viewer>`, three.js), Godot, AR on Android, general sharing | Very large textures make big files |
| **glTF** (.gltf + .bin + images) | Same as GLB, as separate files | Editing pipelines | Keep the files together |
| **FBX** | Mesh, materials, skeletons, animation | Unity, Unreal, Maya, Mixamo-style pipelines | Proprietary (Autodesk); materials don't always translate |
| **OBJ** (+ .mtl) | Mesh, UVs, basic materials | Universal interchange of static meshes | No rigs or animation; basic materials only |
| **STL** | Triangles only, no color or units | 3D printing (every slicer reads it) | No units: slicers assume millimeters |
| **3MF** | Mesh plus units, colors, materials and print settings | 3D printing, especially multicolor | Newer; most current slicers read it well |
| **USDZ** | Packaged USD scene with materials and animation | AR Quick Look on Apple devices | Mostly Apple-centric |
| **BLEND** | A full Blender scene | Opening directly in Blender | Blender-only |

#### Rules of thumb

- **Web or Godot:** GLB.
- **Unity or Unreal with animation:** FBX (or GLB through the engine's glTF importer).
- **Printing single color:** STL is fine; **3MF** if you want units and colors to survive.
- **iPhone AR:** USDZ (`<model-viewer>` can generate one on the fly from a GLB for iOS).
- **When in doubt, download GLB and FBX**, import into Blender, and export whatever you need from there. Blender is the universal translator.

#### The scale trap

STL has no units, so a model exported in meters reads in the slicer as tiny (an 8 cm figurine becomes 0.08 mm). Either scale in Blender before export (Section 22's script exports STL with a 1000× scale so meters become millimeters) or set the scale in the slicer. Always check the dimensions the slicer reports before you print.

> **Try It Yourself (5 mins):** Export the same object from Blender as GLB, OBJ and STL. Compare file sizes and reopen each in Blender. Which ones kept the material color? Which kept the size?

---

### 21. Comparing Generators Fairly

"Tool X is better" claims online are usually one cherry-picked example. If you want to know which tool suits *your* project, run a small, fair test. This is also the best way to train your eye.

#### A fair-test protocol

1. **Fix the input.** Use the exact same prompt text, or the exact same image file, for every tool. Don't rewrite the prompt for one tool because it "needs it."
2. **Match the tier and purpose.** Compare detail models with detail models and low-poly models with low-poly models, at similar polycount targets and texture resolutions. Note the model names and versions.
3. **Same number of tries.** Generate the same number of candidates per tool (three to four) and judge the best of each, not your favorite against the other's worst.
4. **Judge in one place.** Download every result and view them side by side in the same Blender scene or the same viewer, same lighting, same camera angles.
5. **Score against your intent card**, not against general impressiveness. Use a simple 1–5 rubric.
6. **Record cost and time**: credits spent, minutes waiting, minutes of cleanup.

#### A scorecard you can copy

| Criterion (1–5) | Tool A | Tool B | Notes |
| --- | --- | --- | --- |
| Silhouette matches the design | | | |
| Back and sides plausible | | | |
| Thin parts intact | | | |
| Texture fidelity to the input | | | |
| Lighting baked into texture? (5 = none) | | | |
| Topology fit for purpose | | | |
| Mesh health (holes, floaters) after cleanup | | | |
| Rig/animation result (if needed) | | | |
| Credits and time to a usable result | | | |
| License fit for your use | | | |

#### Interpreting the result

You'll usually find each tool wins some rows. That's the useful finding: maybe one gives better shape from your drawings and the other cleaner topology for animation, and you'll use each where it's strong. Results also change with every model release, so re-run your comparison when a tool ships a new model rather than trusting last quarter's verdict (yours or anyone else's).

> [!NOTE]
> **No winner declared here.** This guide deliberately doesn't rank Meshy against Tripo: both ship new models every month or two, and which one suits you depends on your inputs and your destination. The protocol is the durable part.

> **Try It Yourself (20 mins):** Take the results from Sections 17 and 18 into one Blender scene, side by side, and fill in the scorecard. Write two sentences on what surprised you.

---

## Part 4: Finishing: Blender, 3D Printing, Game Engines and the Web

### 22. The Blender Cleanup Pipeline

Every AI model that leaves the generator should pass through Blender (or a similar tool) before it goes anywhere important. Fifteen minutes here prevents a failed eight-hour print, a character that floats above the floor in your game, or a 60 MB file that takes forever to load on a phone.

```mermaid
flowchart TD
    A["Import (GLB/FBX/OBJ)"] --> B["Join parts, delete junk (empties, cameras, lights)"]
    B --> C["Apply transforms"]
    C --> D["Merge by distance, recalculate normals"]
    D --> E["Delete loose bits, fill holes, check non-manifold"]
    E --> F["Decimate or remesh to the target polycount"]
    F --> G["Scale to real size, origin to bottom center"]
    G --> H{"Destination?"}
    H -- "web / game" --> I["UV + bake if needed, export GLB/FBX"]
    H -- "print" --> J["Make watertight, check walls, export STL/3MF"]
```
*Figure 11. The cleanup order. Doing it in this order avoids redoing steps.*

#### The steps in the Blender interface (5.x)

1. **Import:** File > Import > glTF 2.0 (or FBX, OBJ, STL). Look at the Outliner: generators often include an empty parent object, several mesh pieces, sometimes a camera.
2. **Unparent and join:** select all mesh pieces, clear any parent empties while keeping transforms (**Object > Parent > Clear and Keep Transformation**, Alt+P), then **Object > Join** (Ctrl+J) if they should be one object. Now delete empties you don't need.
3. **Apply transforms:** Object > Apply > All Transforms (Ctrl+A). The object's scale should now read 1.0 in the sidebar (N > Item).
4. **Merge duplicate vertices:** Tab into Edit Mode, select all (A), Mesh > Clean Up > Merge by Distance. Generators and format conversions often split vertices along UV seams; merging reconnects the surface (UVs survive).
5. **Fix normals:** still in Edit Mode, Mesh > Normals > Recalculate Outside (Shift+N). Turn on Overlays > Face Orientation: in Blender 4.4+, outward faces keep their normal color and only inward faces turn red (older versions tinted outward faces blue). A red patch on the outside is a flipped face.
6. **Remove debris:** Mesh > Clean Up > Delete Loose removes stray vertices and edges. For tiny floating islands, select one face of the main body, press Ctrl+L to select everything connected, invert (Ctrl+I), and look at what's left before deleting it.
7. **Find holes and bad edges:** Select > Select All by Trait > Non Manifold. Anything highlighted is a hole edge, an edge shared by too many faces, or a stray vertex. Small holes: Mesh > Clean Up > Fill Holes, or select the boundary loop and press F.
8. **Reduce polycount:** add a **Decimate** modifier (Collapse, ratio below 1.0) and watch the face count in the Statistics overlay, or a **Remesh** modifier in Voxel mode for printing (it rebuilds a watertight surface but discards UVs and textures).
9. **Scale and origin:** set the real height in the sidebar's Dimensions, apply scale again, then place the origin at the bottom center (put the 3D cursor there and use Object > Set Origin > Origin to 3D Cursor) and move the object to the world origin.
10. **Export:** File > Export > glTF 2.0 (choose glTF Binary .glb) for web and Godot; FBX for other engines; STL for printing (or 3MF after installing a 3MF extension from Edit > Preferences > Get Extensions, or by saving 3MF from your slicer).

![Four isometric cubes: watertight with every edge shared by two faces, a hole with open edges, an extra fin making an edge shared by three faces, and a flipped face with its normal pointing inward](figures/fig06_manifold.svg)

*Figure 12. The four mesh-health problems you'll meet most often in AI models.*

For printing, the free **3D Print Toolbox** extension (install it from Blender's Extensions, Edit > Preferences > Get Extensions) adds checks for non-manifold edges, thin walls, overhangs and intersecting faces, and reports volume and area.

#### The same pipeline as a script

`code/cleanup.py` in this guide's repository does steps 1–5 and 8–10 and prints a health report (flagging any loose geometry or non-manifold edges from steps 6–7 for you to inspect), so you can process every candidate model the same way. Here it is on the stand-in model from Section 6, a 37×-oversized robot with a flipped foot, floating far from the origin:

```bash
blender -b --factory-startup --python code/cleanup.py -- \
    out/pip_raw.glb --height-mm 80 --max-faces 3000 --out out/pip_clean
```
```text
--- cleanup report ---
faces in / out      : 4320 / 3000
duplicate verts     : 6618 merged
size (mm)           : 52.9 x 54.5 x 80.0
separate shells     : 7
non-manifold edges  : 0  (boundary/open edges: 0)
loose vertices      : 0
approx volume       : 81.2 ml
watertight?         : yes
wrote out/pip_clean.glb and out/pip_clean.stl
```

The heart of it is a few `bmesh` calls; this excerpt is the "merge and fix normals" step:

```python
import bmesh

bm = bmesh.new()
bm.from_mesh(obj.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5 * max(obj.dimensions))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(obj.data)
bm.free()
```

Read the report like a checklist. **Faces in/out** tells you whether decimation ran. **Duplicate verts merged** in the thousands is normal for a glTF import. **Size** should match what you asked for. **Separate shells** above 1 means the model is several overlapping pieces (here: body, eyes, lantern, feet); that's fine for games and most slicers, but a voxel remesh will fuse them into one solid if your slicer complains. **Non-manifold edges** must be 0 for printing.

#### UVs and baking (for game and web models)

If you decimated or remeshed heavily, the texture may smear or disappear. The classic fix is to **bake**: keep the original high-poly textured model, make a low-poly copy, give the copy clean UVs (Edit Mode > UV > Smart UV Project), add a new blank image to its material, and in the Cycles render engine's Bake panel use **Selected to Active** to bake the high-poly model's color and surface detail (as a normal map) onto the low-poly one. It's a twenty-minute skill worth learning once; Blender's manual covers it under Render > Cycles > Baking. When a generator offers a built-in low-poly-with-baked-normals option, try that first.

> [!TIP]
> **Save a .blend for every model.** Keep `3d/blender/pip_cleanup.blend` with the raw import on a hidden collection and the cleaned version next to it. When you need a different export next month, you start from there instead of from the generator.

> **Try It Yourself (20 mins, no credits):** Run `make_stand_in.py` and then clean `out/pip_raw.glb` *by hand* with the ten steps above. Compare your result with the script's report: same size, zero non-manifold edges, one origin at the feet?

---

### 23. 3D Printing an AI Model

Holding a figurine of a character you designed is one of the most satisfying things in this whole guide. It's also where AI models fail most often, because printers demand things generators never think about: solid volume, minimum thicknesses and support from below.

#### FDM vs. resin

| | FDM (filament) | Resin (MSLA/SLA) |
| --- | --- | --- |
| How it works | Melts plastic and draws layers with a nozzle | Cures liquid resin layer by layer with light |
| Detail | Good; visible layer lines; fine details below the nozzle width (often 0.4 mm) disappear | Excellent; great for small figurines and faces |
| Post-processing | Remove supports, optional sanding and paint | Wash in alcohol, UV cure, remove supports, wear gloves |
| Mess and safety | Low; ventilate for some plastics | Uncured resin irritates skin and can cause allergic sensitization: nitrile gloves, eye protection, ventilation, and dispose of waste as the resin maker directs |
| Multicolor | Yes, with a multi-material system (AMS-type changers, MMU-type units) | Mostly single color; paint afterward |

For an 80 mm figurine, both work. Resin gives crisper details on small faces; FDM is easier and cleaner to live with. If you don't own a printer, makerspaces, libraries and online print services will print your STL or 3MF.

#### Make it printable

1. **Watertight** (Section 22): zero non-manifold edges, no holes, normals out. Overlapping separate shells are usually fine; if the slicer complains, voxel-remesh into one solid.
2. **Minimum thickness:** rules of thumb are about 1–1.2 mm minimum for FDM walls and thin parts (two or three nozzle widths), and roughly 0.5–1 mm for resin details, more for anything that must survive handling. Thin antennae, fingers and sword blades are where AI models fail; thicken them in Blender (Sculpt Mode's Inflate brush, or scale those parts up) or accept that they'll break.
3. **Flat base:** add a disc or cut the bottom flat (Blender's Bisect tool in Edit Mode) so the figure stands and sticks to the build plate.
4. **Real size:** set the height in millimeters (or export meters × 1000, as the cleanup script does) and confirm the dimensions in the slicer.
5. **Hollow for resin:** a solid resin figure wastes resin and can crack; slicers can hollow it to a shell (1.5–2 mm is common) but then you **must add drain holes** near the build-plate side so trapped resin can escape and suction doesn't pull the print off.

![Left, FDM: a round figure on the build plate with a 45-degree overhang that needs no support and a horizontal arm held up by supports. Right, resin: a hollowed shell hanging upside down from the build plate on supports, with a drain hole near the plate side](figures/fig07_printing.svg)

*Figure 13. FDM prints bottom-up and needs support under overhangs past about 45°; resin prints upside down, tilted, hollowed, with drain holes.*

#### Supports and orientation

FDM printers can bridge short gaps and print slopes up to about 45° from vertical without support; anything flatter needs **supports**. Orient the model to put the fewest important surfaces against supports (support marks scar the surface), and let the slicer generate **tree** or organic supports, which are easier to remove from figurines. For resin, tilt the model 20–45° so each layer's cross-section is small, and let the slicer add supports on the side that faces the plate.

#### Splitting big or complex models

Large figures, or ones with parts sticking out in every direction, print better in pieces: head, body, accessories. Cut in Blender with the Bisect tool (or Boolean with a box), add a peg on one side and a matching hole on the other (with about 0.2 mm of clearance for FDM), and print each part in its best orientation. Meshy's print tools can split a model into parts with matching connector joints automatically; check its fit before printing a whole set.

#### Multicolor

For multicolor FDM, separate the model into color regions (as separate objects or painted regions), export **3MF**, and assign a filament to each region in the slicer. Some generators can prepare a model for multicolor printing by reducing its texture to a few printable colors. The low-tech alternative is honestly great: print in gray, prime and paint with acrylics. Painting a figurine is also more of *you* in the final object.

> [!CAUTION]
> **Resin safety is not optional.** Wear nitrile gloves and eye protection whenever handling uncured resin or wet prints, work in a ventilated space, keep resin away from kids and pets, and never pour resin or resin-contaminated alcohol down a drain. Follow your resin's safety data sheet. Isopropyl alcohol used for washing is flammable.

> **Try It Yourself (20 mins):** Load `out/pip_clean.stl` from the cleanup script into a free slicer (PrusaSlicer, OrcaSlicer, Bambu Studio or Cura). Check that it reads as about 80 mm tall, enable supports, and look at the layer preview: where do supports go, and how long would it take to print?

---

### 24. Using Assets in a Game Engine

A clean GLB or FBX drops into any modern engine. The details differ by engine; the checks are the same.

#### Godot 4

Godot treats **glTF 2.0** (GLB) as its preferred 3D format. Copy the GLB into your project folder and it appears in the FileSystem dock as an importable scene; double-click it to open the Advanced Import Settings, where you can generate collision shapes, set animation loop modes and adjust materials. Instance it into a level and check its scale against Godot's default 1 unit = 1 meter. Godot 4.7 (June 2026, with maintenance releases since) is the current stable line; these steps apply to any Godot 4.x.

#### Unity and Unreal

Both engines import **FBX** natively, and both can import glTF (Unity through Unity's own glTFast package; Unreal through its Interchange import pipeline). Watch the units: Unity treats 1 unit as 1 meter, while Unreal's unit is 1 centimeter, so an unscaled model can arrive 100× too small or too big. For animated characters, check that the skeleton imports as a single rig and that each animation clip shows up.

#### The checklist for any engine

- **Scale:** stand your model next to a 1 m cube or the engine's default character.
- **Origin:** the model's feet should sit at its origin (Section 22), or it will float or sink.
- **Forward axis:** engines disagree about which way is "forward." If your character walks backward, rotate it 180° in Blender and re-apply transforms.
- **Polycount and texture size:** within your budget (Section 19).
- **Collision:** use a simple capsule or box for characters, not the render mesh.
- **Materials:** PBR maps should come through; if a material looks flat, check that roughness/metallic weren't mis-assigned.
- **Licensing:** keep a `CREDITS.md` or credits screen listing tools and any attribution required (free-tier CC BY 4.0 models need it).

> **Try It Yourself (15 mins):** Create a new Godot project, add a 3D scene, drop `out/pip_clean.glb` into the FileSystem dock and drag it into the scene beside a 1 m MeshInstance3D box. Is Pip 8 cm tall as expected? (It should be tiny.) Re-export from Blender at a game-friendly 1.2 m height and compare.

---

### 25. AI Models on the Web with `<model-viewer>`

Google's open-source **`<model-viewer>`** web component lets you put an interactive 3D model on a web page with one HTML tag: drag to rotate, scroll to zoom, AR on supported phones. It reads GLB, and on iOS it can hand the model to Apple's AR Quick Look. The current version in December 2026 is 4.4.

#### The minimum page

```html
<script type="module"
  src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.4.0/model-viewer.min.js"></script>

<model-viewer src="pip.glb" alt="Pip, a round mossy robot holding a lantern"
  camera-controls auto-rotate shadow-intensity="1" ar>
</model-viewer>
```

That's a working 3D viewer. Useful attributes:

- `camera-controls`: lets visitors orbit and zoom.
- `auto-rotate`: a slow turntable until someone interacts.
- `poster="pip-poster.webp"`: an image shown while the model loads (do this; GLBs can take seconds on mobile).
- `ar`: shows an AR button on supported devices.
- `exposure` and `shadow-intensity`: quick lighting tweaks.
- `alt`: describes the model for screen readers. Always set it.

#### Serving it locally

Browsers block loading files straight from disk for module scripts and models, so run a tiny local web server from the folder that contains the page and model:

```bash
cd web
python3 -m http.server 8000
# then open http://localhost:8000 in a browser
```

#### Keep it light

Aim for a GLB under about 5 MB for pages people will open on phones: decimate in Blender (Section 22), use 1K–2K textures, and consider exporting with **Draco** mesh compression (a checkbox in Blender's glTF exporter, which `<model-viewer>` can decode). Test on a real phone over a cellular connection, not just your desktop.

#### Adding sound

Browsers block autoplay with sound, so start music from a click with a plain `<audio>` element and a button. Section 32 builds the full launch page with both; the tested file is `code/site/index.html` in this guide's repository. (The Pro Enough Guide to JavaScript covers events and the DOM if you want to go further.)

> **Try It Yourself (10 mins):** Copy `code/site/index.html` and `out/pip_clean.glb` (renamed `pip.glb`) into a folder, start `python3 -m http.server 8000` there, and open the page. Rotate the model, then open your browser's developer tools and find the "model loaded" message in the console.

---

## Part 5: The Running Project: Priya's Mascot Launch

### Priya's Mascot Launch: Tools That Work Together (Sections 26–33)

Here's a situation many solo creators will recognize. **Priya** is a student and hobby game developer finishing a small cozy puzzle game called *Moss & Lantern*. She wants to announce it with a little launch page: a mascot named **Pip** (a round, moss-covered robot who carries a lantern) that visitors can spin around, a theme song, and a looping title-screen tune. She also wants a printed Pip figurine for her desk and for the game's booth at a local indie showcase.

She has two weekends, about \$50 to spend, a decent laptop, and access to an FDM printer at her library's makerspace. She can draw, plays a little ukulele, and has never made a 3D model or a song.

The next eight sections follow her project in order, using everything from Parts 1–4. Each one starts with the **problem**, shows **what she did**, and notes **what she'd tell you**. Priya, her game and her results are fictional, and the specific outcomes (which take worked, which tool did better at what) are illustrative of *her* inputs on *her* weekend; yours will differ, especially as the tools ship new models.

---

### 26. The Brief, the Budget and the Log

**The problem:** Priya's first instinct is to open all three tools and start clicking. Instead she spends twenty minutes on the loop from Section 4, because she has limited credits and only two weekends.

#### The brief

```text
PROJECT: Pip launch kit for Moss & Lantern

WHO:     cozy-game players, mostly 15-30, on phones; showcase visitors
WHERE:   launch web page; in-game title screen; an 80 mm desk figurine
GOOD =   - theme: hummable chorus after one listen, warm, ~2:30, vocals
         - title loop: instrumental, same feel, loops for minutes without a click
         - Pip: silhouette readable as a 64 px icon; stands on its own as a print
         - page: loads in under 3 s on a phone
MUST:    - original: my character, my lyrics, no artist names in prompts
         - commercial rights (the game will be sold, cheaply)
         - honest credits on the page and in the game
BUDGET:  ~$50: one month each of Suno Pro, Meshy Pro, Tripo's entry plan (cancel after)
```

#### Why paid plans

She checks each tool's plan page (Sections 7, 17, 18). The game will be sold, so she wants commercial rights without attribution puzzles: Suno's paid plans assign output rights and include commercial use; Meshy's paid plans are private and customer-owned; Tripo's paid plans are private with commercial use. One month of each lands around \$50 at December 2026 prices. She sets calendar reminders to cancel all three before they renew, and before canceling she downloads everything she needs, because downloads, not generations, are what the plans count.

> [!NOTE]
> **The free path works too.** Everything in Part 5 can be practiced on free tiers: you'd just be limited to personal use, Meshy's free downloads and CC BY attribution, and Tripo's public free models. Do your *learning* free and your *shipping* paid.

#### References she made herself

Before generating anything, Priya draws Pip: a front view and a side view in marker on white paper, plus a back view, all the same height. She keeps Pip's lantern **separate from its hand** (connected by a short, thick handle) because she knows from Section 19 that fused props make rigging hard, and from Section 23 that thin handles snap in print. She photographs the sheet in daylight, crops each view, and paints flat colors in a free image editor: moss green top, copper body, a warm yellow lantern.

She also hums the chorus idea into her phone's voice memo app and strums the chords on her ukulele (C, Am, F, G, the most common progression in pop) so she has a melody of her own to upload if the generator's melodies don't feel like Pip.

#### The log

```text
date,tool,model,input,settings,credits,result,verdict
2026-12-05,suno,v6,"lyrics v1 + style A",custom,—,2 takes,"chorus great, verse 2 rushed"
```

Every generation gets a line. It takes five seconds each and it's how she'll write the credits in Section 33.

**What she'd tell you:** "The drawings took an hour and saved me a whole day. Every time a result was weird, I could compare it to the sheet and know exactly what was wrong."

---

### 27. The Theme Song

**The problem:** a warm, hummable theme with vocals, about two and a half minutes, with lyrics about Pip that don't sound like a greeting card.

#### Lyrics first

Priya writes the lyrics on paper using Section 10's rules: syllable-matched lines, an open-vowel hook ("home"), the title line twice per chorus. She tags the sections:

```text
[Intro: ukulele and glockenspiel]

[Verse 1]
Morning mist on the garden wall
Copper footsteps down the hall
Little light that the night forgot
Ticking softly in a flowerpot

[Pre-Chorus]
Hold it high, hold it high

[Chorus]
Carry the lantern, carry it home
Through the moss and the old grey stone
Nobody's lost if the light is shown
Carry the lantern home

[Verse 2]
Puzzles hiding in the ivy deep
Doors that open while the others sleep
One small robot and a single spark
Teaching shadows how to share the dark

[Pre-Chorus]
Hold it high, hold it high

[Chorus]
Carry the lantern, carry it home
Through the moss and the old grey stone
Nobody's lost if the light is shown
Carry the lantern home

[Bridge: softer, half-time]
Even the smallest light
Draws a map across the night

[Chorus: full, choir joins]
Carry the lantern, carry it home
Through the moss and the old grey stone
Nobody's lost if the light is shown
Carry the lantern home

[Outro: ukulele alone]
[End]
```

#### The style prompt and the first batches

```text
Styles:  cozy indie folk-pop, 96 BPM, ukulele, glockenspiel, soft brushed drums,
         upright bass, warm female vocal, hopeful, gentle build, handclaps in chorus
Exclude: electric guitar, autotune, heavy reverb
```

She generates three batches on v6, changing one thing at a time: first as written, then with Weirdness lowered (the first batch wandered into a jazz bridge), then with the tempo nudged to 100 BPM because the verses dragged. Six takes in all. She listens to each once with her eyes closed, then scores them against the brief: *hummable chorus*, *warmth*, *lyric clarity*. Take 5 wins: a lovely chorus melody and a vocal that fits Pip. It has two problems: "flowerpot" comes out as "flower-pop," and the song ends abruptly after the bridge instead of doing the last chorus.

#### Fix, don't reroll

- **The word:** a single-line lyric edit, with "flowerpot" spelled "flower pot" as two words. Second try sings it right.
- **The ending:** she uses **Extend** from just before the bridge's end with the final chorus and outro tags. One of the two extensions lands the outro on solo ukulele, exactly as tagged.

She also tries uploading her own ukulele-and-humming memo as an audio reference for one batch. Those takes keep her chord progression and the shape of her hummed chorus, and she likes the feeling that the melody is hers; the extended Take 5 still sounds better overall, so she keeps it and saves the upload takes for the in-game ending music.

#### Download and finish

She downloads the finished song as WAV, plus stems, within her Pro plan's monthly allowance (Section 7) and drops them into a REAPER project (60-day trial).

- **Arrangement:** trims the half-second of silence at the start; the extension seam is inaudible, so she leaves it alone.
- **Mix:** vocal up 1.5 dB, a high-pass at 35 Hz on the full mix, a gentle de-esser on the vocal stem, a small cut around 3 kHz on the drums stem, which were harsh on phone speakers.
- **Her part:** she records herself playing the ukulele intro and doubles the glockenspiel line in the final chorus with a toy glockenspiel and her phone. Two small human parts, and she can hear the difference.
- **Masters:** one at about −14 LUFS for the web page and any streaming release, one at −18 LUFS for the game so it sits under sound effects.

**What she'd tell you:** "Writing my own lyrics was the best decision. The AI was great at singing them and terrible at writing them. And fixing one word cost way less than rolling the whole song again."

---

### 28. The Title-Screen Loop

**The problem:** the game's title screen needs an instrumental that loops forever without a click and matches the theme's feel.

#### Generate

She asks for steady, loop-friendly music in the same world, using the theme's style as a starting point:

```text
Styles:  cozy indie folk instrumental, 100 BPM, ukulele, glockenspiel, soft shaker,
         upright bass, warm, steady, consistent energy, no big build, loopable
```

With the instrumental option on, two batches give her a take whose middle section is perfect: an 8-bar ukulele-and-glockenspiel figure that sounds like the theme's verse without the singer. The intro and ending are too dramatic to loop, but she only needs the middle.

#### Cut on the bars and crossfade

At 100 BPM, 8 bars of 4/4 is 19.2 seconds. In Audacity she trims the take to start on the downbeat where the figure begins, exports a 16-bit WAV, and runs the loop script with a 40 ms crossfade:

```bash
uv run --with numpy python code/make_loop.py music/raw/title_take2_trimmed.wav \
    music/final/title_loop.wav --bpm 100 --bars 8 --fade-ms 40
```

The script prints the loop length and the before-and-after "seam jump," as in Section 11. She loops it in Audacity for three minutes while doing something else. No click, no stumble.

#### Into the game

She converts the loop to OGG Vorbis for the game, imports it into Godot and enables looping in the import settings. On the title screen it plays at −18 LUFS like the in-game theme.

**What she'd tell you:** "I stopped trying to get a perfect loop out of the generator. Getting a perfect *eight bars* and cutting it myself took ten minutes."

---

### 29. Pip in 3D: The Same Input, Two Tools

**The problem:** Pip has to become a 3D model good enough for a web viewer, a rigged in-game character and a printed figurine. Priya doesn't know which tool will handle her drawings best, so she runs Section 21's fair test.

#### The test

- **Inputs:** the same three cleaned-up views (front, side, back) for both tools' multi-view input, plus the front view alone for single-image runs. Same files, no per-tool edits.
- **Models:** each tool's high-detail model for the figurine, and each tool's clean-topology model (Meshy's Smart Topology, Tripo's P-series smart mesh) for the game character, both aimed at about 15,000 faces.
- **Tries:** three generations per tool per purpose. She judges the best of each.
- **Judging:** she downloads all the winners as GLB, runs each through `cleanup.py` for an identical height and a health report, and places them side by side in one Blender scene with the same lighting and camera angles.

Before texturing anything, she reviews the gray meshes. One single-image result has guessed Pip's back as a smooth dome, missing the battery hatch on her back view; the multi-view results get it right in both tools. She keeps going with multi-view only, which saves credits on texturing results she'd never use.

#### Her scorecard

| Criterion (1–5) | Meshy | Tripo | Notes |
| --- | --- | --- | --- |
| Silhouette matches the drawings | 5 | 4 | Tripo's lantern a bit larger than drawn |
| Back and sides plausible | 5 | 5 | Multi-view fixed the back on both |
| Thin parts intact | 3 | 3 | Lantern handle thin on both |
| Texture fidelity to her colors | 5 | 4 | Copper tone closer on Meshy in her run |
| No baked lighting in texture | 4 | 4 | Slight top highlight on both |
| Topology fit for animation | 4 | 5 | Tripo's quad result rigged with less fuss in her run |
| Health after cleanup | 4 | 4 | One floating fragment each |
| Credits and time to usable | 4 | 4 | Similar share of each month's plan |

#### The decision

No single winner, which is the usual result (Section 21). In *her* run, the high-detail Meshy model looked most like her drawings, so it becomes the **figurine and web** model; the Tripo smart-mesh model rigged and animated more cleanly, so it becomes the **in-game character**. Both are paid-plan generations, so both are cleared for her commercial use, and she notes which file came from which tool in her log for the credits.

She uses the tools' auto-rigging on the game model, tries a walk and an idle from the animation library, and exports FBX for safety and GLB for Godot. Pip's lantern, kept separate in her drawing, rigs as an accessory parented to the hand bone, exactly as she hoped.

**What she'd tell you:** "Running both was worth the extra month's subscription. I'd have been annoyed with either tool alone, because each one was best at a different half of what I needed."

---

### 30. Cleanup in Blender

**The problem:** the figurine/web model comes out of the generator at a random size, with a fragment floating near Pip's foot, a lantern handle that's thinner than in her drawing, and a texture with a faint white highlight painted on top of the head.

#### The pass

She runs the script first for a quick report, then opens the model in Blender to fix what the script can't:

```bash
blender -b --factory-startup --python code/cleanup.py -- \
    3d/raw/pip_meshy_detail_v3.glb --height-mm 80 --out 3d/export/pip_print
```

The report flags two separate shells where she expected one, and the fragment shows up as soon as she selects Pip's body and uses Ctrl+L, Ctrl+I to select everything *not* connected. She deletes it and re-runs the report: one shell, zero non-manifold edges.

**The thin handle:** in the side view, Blender's measuring tool shows the handle at about 0.6 mm thick at 80 mm scale, too thin for an FDM nozzle (Section 23). She selects the handle in Edit Mode and scales it outward a little (Alt+S, Shrink/Fatten), bringing it past 2 mm, then checks again with the 3D Print Toolbox's Thickness check.

**The baked highlight:** in Blender's Texture Paint mode she samples the moss color next to the highlight and paints over it with a soft brush, then saves the image back into the GLB's material. Two minutes.

**Two exports from one .blend:**

- For the **web**: decimated to about 40,000 triangles with a Decimate modifier, textures resized to 2K, exported as GLB with Draco compression. The file shrinks from 28 MB to about 3 MB.
- For **printing**: full detail, voxel-remeshed into one watertight solid (texture doesn't matter for a single-color print), bottom bisected flat, exported as STL at 80 mm (or 3MF via a Blender 3MF extension, which keeps the units).

**What she'd tell you:** "The floating bit would have printed as a little spaghetti mess, and the handle would have snapped. The report took one second and caught both."

---

### 31. Printing the Figurine

**The problem:** an 80 mm Pip on the makerspace's FDM printer, standing upright, with a lantern that survives handling.

#### Slicing

She loads the STL into the makerspace's slicer and checks the reported height (80 mm, good). Upright is the natural orientation: the flat-bottomed feet sit on the plate. The slicer's overhang preview shows red under Pip's chin and under the lantern arm. She turns on **tree supports**, chooses 0.12 mm layers for smoother curves on the round body, and adds a brim because the feet are small. Estimated time: a few hours.

#### First print

The body prints beautifully. The lantern doesn't: the tree support under it leaves a scarred bottom, and when she snaps the supports off, the handle breaks at its thinnest point even after thickening.

#### The fix: split it

Back in Blender, she separates the lantern from the hand with the Bisect tool, adds a 3 mm peg to the lantern and a matching hole (with 0.2 mm clearance) in the hand, and exports two STLs. The lantern now prints on its side with no supports at all, and the peg slots in with a drop of glue. Second print: clean.

#### Finishing

Priya primes the gray print and paints it with acrylics: moss green, copper, and a glow-in-the-dark yellow for the lantern. She seals it with matte varnish. It's the first object in the project that is entirely her hands on top of the AI's geometry, and it's the one people at the showcase pick up.

> [!TIP]
> **Print a small test first.** Before committing hours, print the trickiest part (here, the lantern) at full size, or the whole model at 40% scale. A 20-minute test print is the cheapest debugging tool in 3D printing.

**What she'd tell you:** "Splitting the model felt like cheating. It isn't. It's how real figurines are made."

---

### 32. The Launch Page

**The problem:** one web page where Pip spins in 3D, the theme plays on a click, and everything loads fast on a phone.

#### The page

She starts from Section 25's minimal page and ends up with this (the same file is `code/site/index.html` in this guide's repository; it was tested in December 2026 with a cleaned model, and the model loaded and rendered in a Chromium browser):

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Meet Pip</title>
  <script type="module"
    src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.4.0/model-viewer.min.js"></script>
  <style>
    body { font-family: system-ui, sans-serif; margin: 0; background: #0f172a; color: #e2e8f0; }
    main { max-width: 760px; margin: 0 auto; padding: 24px; }
    model-viewer { width: 100%; height: 420px; background: #1e293b; border-radius: 12px; }
    button { font-size: 1rem; padding: 10px 18px; border-radius: 8px; border: 0; cursor: pointer; }
    .credits { font-size: 0.85rem; color: #94a3b8; }
  </style>
</head>
<body>
<main>
  <h1>Meet Pip</h1>
  <p>The little lantern robot from <em>Moss &amp; Lantern</em>. Drag to spin, scroll to zoom.</p>

  <model-viewer id="pip" src="pip.glb" alt="Pip, a round mossy robot holding a lantern"
    camera-controls auto-rotate shadow-intensity="1" exposure="1.1"
    poster="pip-poster.webp" ar>
  </model-viewer>

  <p>
    <button id="play">Play the theme</button>
    <audio id="theme" src="theme.mp3" preload="none"></audio>
  </p>

  <p class="credits">
    Character design, lyrics and editing by Priya. Music generated with Suno and mixed by hand;
    3D model generated with an AI 3D tool and cleaned up in Blender.
  </p>
</main>
<script>
  // Browsers block autoplay with sound, so start the music from a click.
  const audio = document.getElementById("theme");
  const button = document.getElementById("play");
  button.addEventListener("click", async () => {
    if (audio.paused) {
      try { await audio.play(); button.textContent = "Pause"; }
      catch (err) { console.warn("could not play audio:", err); }
    } else {
      audio.pause(); button.textContent = "Play the theme";
    }
  });
  audio.addEventListener("ended", () => { button.textContent = "Play the theme"; });
  document.getElementById("pip").addEventListener("load", () => console.log("model loaded"));
</script>
</body>
</html>
```

On her real page, she names the specific tools in the credits line ("generated with Meshy"), because the more specific the credit, the more honest it is.

#### Making it fast

- **Model:** the 3 MB Draco-compressed GLB from Section 30.
- **Poster:** a WebP screenshot of Pip from Blender, about 40 KB, shown instantly while the model loads.
- **Music:** a 192 kbps MP3 of the −14 LUFS master, about 3.5 MB, with `preload="none"` so it only downloads when someone clicks Play.
- **Test:** on her phone over cellular data, the poster appears immediately and Pip spins within a couple of seconds. On an iPhone, the AR button places Pip on her actual desk next to the printed figurine, which becomes the launch post's photo.

She hosts the folder on a free static-site host and links it from the game's store page.

**What she'd tell you:** "The page is twenty lines of HTML. All the real work was making the files small and honest."

---

### 33. Retrospective: Cost, Time and What Was Human

**The problem:** before she posts, Priya wants to be able to answer three questions honestly: what did it cost, what did the AI do, and what did *she* do?

#### Cost and time (her fictional numbers)

| Item | Spend | Notes |
| --- | --- | --- |
| Suno Pro, 1 month | about \$10 | Used a small fraction of the credits and a few of the 20 downloads |
| Meshy Pro, 1 month | about \$20 | About a fifth of the 1,000 credits |
| Tripo entry plan, 1 month | roughly \$15–20 | A similar share of its allowance |
| Filament, paint, varnish | already owned / a few dollars | Makerspace printer |
| Her time | two weekends | Roughly a third generating, two thirds finishing |

The most expensive thing in the project was her time, and most of it went to finishing: lyrics, mixing, cleanup, printing, painting, the page. That ratio is normal and it's the point of this guide.

#### What was human

From her log she writes a short **making-of** note that she keeps with the project files:

```text
Pip launch kit: how it was made
- Character design: Priya (drawings: front/side/back, flat colors)
- 3D: generated from Priya's drawings with Meshy (figurine/web model) and Tripo (game model),
  paid plans; cleaned up, repaired, thickened, split and repainted in Blender by Priya
- Figurine: printed at a makerspace; primed and hand-painted by Priya
- Theme lyrics: Priya. Music and vocal performance: generated with Suno v6 (Pro plan),
  edited (lyric fix, extension), mixed and mastered by Priya; ukulele intro and
  glockenspiel double performed by Priya
- Title loop: generated with Suno (instrumental), cut and looped by Priya
```

That note does three jobs. It's the honest credit for the page and the game. It answers platform AI-disclosure questions accurately (Section 35): the song is "partly" AI, not "none." And if she ever applies to register copyright in her work, it's exactly what the U.S. Copyright Office asks applicants to describe: which parts a human made and which parts AI generated (Section 34).

#### What she'd do differently

- Draw the lantern handle thicker from the start.
- Try her own hummed melody earlier; it would have saved a batch.
- Cancel the subscriptions the same day she finished downloading (she nearly forgot one).

> **Try It Yourself (30 mins):** Run a miniature version of Part 5 on free tiers: one drawing of your own, one 3D generation, the cleanup script, one short instrumental and the loop script, and the launch page from `code/site/` serving your model. Write your own making-of note. You'll have touched every step of the loop.

---

## Part 6: Rights, Ethics and Troubleshooting

### 34. Who Owns What: Plans, Licenses and Copyright

This is the section people skip and then wish they hadn't. There are two separate questions, and they have different answers: **what does the tool's contract let you do with the output**, and **does copyright law protect the output at all**?

> [!IMPORTANT]
> **This is not legal advice.** It's a plain-English map of the terms and official guidance as of December 2026, mostly from a US perspective. Terms of service change often and laws differ by country. For anything with real money or a real dispute attached, read the current terms yourself and talk to a lawyer who handles copyright.

#### Question 1: what the contract says

Each tool's terms of service decide what you may do with outputs, and the answer usually depends on your plan *at the time you generated* (and, for Suno, downloaded) the output.

| Tool | Free tier | Paid tiers | Watch for |
| --- | --- | --- | --- |
| **Suno** | Personal, non-commercial use only | Suno assigns its rights in outputs to you; commercial use allowed for songs downloaded within your plan's allowance | No retroactive license for songs made on Free; don't strip Suno's watermark/metadata; Voices only of your own voice |
| **Meshy** | CC BY 4.0: commercial use allowed **with attribution** | Private, customer-owned, commercial use | Free downloads limited; credit Meshy properly for free-tier models |
| **Tripo** | Models are public; Tripo's terms reserve broad rights over free outputs (its marketing has cited CC BY 4.0) | Private, commercial use; Tripo says it doesn't train on paid users' inputs/outputs | The conflict on free outputs: treat them as non-commercial |
| **Others** (ElevenLabs, image and video tools) | Often non-commercial or limited | Commercial rights vary by plan and by use (ads, client work, streaming) | Some music terms distinguish social posts from ads or client work |

All of these are December 2026 snapshots. Two habits protect you: **screenshot or save the pricing page and terms** on the day you generate something important (put it in your project folder), and **make anything you might sell on a paid plan**.

Remember the input side too. Every tool requires that you have the rights to what you upload. Your own drawings, recordings and photos: fine. A screenshot of someone else's character, a commercial song, a photo of a stranger: not fine, and the platforms screen for some of it.

#### Question 2: what copyright law says (US)

In January 2025 the **U.S. Copyright Office** published *Copyright and Artificial Intelligence, Part 2: Copyrightability*. Its main conclusions, in plain English:

- Copyright protects **human authorship**. Material generated entirely by AI is not protected.
- **Prompts alone** don't make you the author of the output, because prompts don't give enough control over the expressive result.
- **Using AI as a tool doesn't disqualify a work.** Protection is available for human contributions that are perceptible in the result, such as your own artwork used as an input that shows up in the output, and for your **creative selection, arrangement and modification** of AI material.
- No new law is needed; existing principles apply case by case.

The courts agree on the core point. In *Thaler v. Perlmutter*, the D.C. Circuit held in 2025 that a work credited solely to an AI system can't be registered, and in March 2026 the Supreme Court declined to hear the appeal, leaving that ruling in place.

When you register a work that contains AI-generated material, the Copyright Office expects you to **disclose** the AI-generated parts and claim only the human-authored parts (your lyrics, your drawing, your arrangement and edits). Priya's making-of note in Section 33 is exactly that list.

What this means in practice:

- **Your lyrics are yours.** Your drawings are yours. Your recorded ukulele is yours. Your arrangement, edits and paint job can be yours.
- **The raw generated audio or mesh may have no copyright at all**, which means a paid plan's "assignment of rights" may assign less than it sounds like. You may own the file and the contract rights, but others could be free to copy parts that aren't protected. Suno's terms say this explicitly: it doesn't promise copyright exists in any output.
- **The more of you in the work, the stronger your position**, legally and creatively. That's one more reason to write your own lyrics and draw your own characters.

```mermaid
flowchart TD
    A["Q1: Did your plan's license allow commercial use?"] -- "yes" --> B["Q2: Were all your inputs yours to use?"]
    B -- "yes" --> C["Q3: Free of real artists, voices, people and famous characters?"]
    C -- "yes" --> D["Q4: Does the license need credit (e.g. CC BY)? Add it."]
    D --> E["Publish: disclose AI where asked, keep your log"]
    A -- "no / unsure" --> X["Personal use only"]
    B -- "no" --> Y["Stop: input rights problem"]
    C -- "no" --> Z["Stop: see Section 36"]
```
*Figure 14. A quick commercial-use check. It's a thinking aid, not legal advice.*

#### Training data, briefly

Whether training generators on copyrighted work without permission is lawful is the subject of ongoing lawsuits and a separate Copyright Office report (Part 3, on generative AI training, released in pre-publication form in May 2025). That debate doesn't change your day-to-day rules above, but it's why some companies now emphasize licensed training data and industry partnerships, and why some artists avoid generators entirely. Both positions deserve respect.

#### Outside the US

Other countries handle this differently, and some have specific provisions for computer-generated works that are themselves under review. If you live or sell outside the US, look up your own country's copyright office guidance.

> **Try It Yourself (10 mins):** For one output you've made, write down: the plan you were on, the date, what the terms said about commercial use that day, and which parts of the final piece are human-made. If you can't answer the first three, that output is personal-use only until you can.

---

### 35. Releasing AI Music and Art: Platforms, Disclosure, Content ID and the Lawsuits

Making something is one set of rules; putting it on a platform is another. Platforms set their own policies, mostly aimed at spam, impersonation and honest labeling rather than at AI as such.

#### Streaming services

- **Spotify** (policy announced September 2025): bans unauthorized vocal impersonation and AI voice clones of artists unless the artist authorized it; runs a music spam filter against mass uploads, duplicates and artificially short tracks; and supports an industry-standard way (through **DDEX**, the music industry's metadata standard) for labels and distributors to disclose AI use in vocals, instrumentation or post-production. In 2026 it began showing those AI credits in song credits. Spotify says disclosure itself doesn't cause down-ranking.
- **YouTube** requires creators to disclose **realistic** altered or synthetic content (something viewers could mistake for a real person, place or event) using a setting in YouTube Studio; failing to disclose repeatedly can lead to labels being added, removal or Partner Program penalties. Music partners can declare tracks as fully AI, partly AI or not AI. In December 2026 YouTube announced it is rolling out a change that excludes **fully AI-generated** music from subscription payouts, alongside detection of AI imitations of participating artists' voices.
- Other services have their own rules; some detect and tag AI tracks automatically.

#### Distributors

To get a song onto streaming services you go through a **distributor** (DistroKid, TuneCore, CD Baby and many others). Their AI policies differ a lot and changed repeatedly in 2025–2026: some accept AI-assisted music with disclosure, some refuse fully AI-generated tracks, and several don't allow AI-generated tracks into **YouTube Content ID**. Before you upload, read your distributor's current AI policy and answer its AI questions honestly.

#### Content ID and fingerprinting problems

**Content ID** and similar systems match uploads against registered reference audio. Two problems hit AI music:

1. **You may be claimed.** Generators can produce material similar to existing recordings, or to another user's output from the same tool, so a song can draw a claim you didn't expect.
2. **You may not be able to claim.** Content ID requires that the rights holder have *exclusive* rights to the registered material. Raw AI output that may lack copyright, or that resembles other users' outputs, is a poor fit, and registering it can cause false claims against other creators. Don't enroll purely generated tracks in Content ID.

The safest music to release is music with substantial human authorship: your lyrics, your melody, your performance on top, your mix.

#### Games, art and 3D marketplaces

**Steam** asks developers to disclose AI-generated content when submitting a game, including whether it's pre-generated (like Priya's assets) or generated live while the game runs. Many asset marketplaces and art communities require AI-generated work to be labeled, and some don't accept it at all. Look up the rules where you plan to publish.

#### The lawsuits, in general terms

In June 2024 the three major record companies (Universal, Sony and Warner), coordinated by the RIAA, sued Suno and Udio over the use of copyrighted recordings in training. Since then, some of those disputes have turned into licensing deals: Universal settled with Udio in October 2025, and Warner reached settlements and partnerships with both Udio and Suno in November 2025; Suno's v6 announcement names Warner Music Group among its partners. As of late 2026, other label claims against Suno were still being litigated. None of this has produced a court ruling on whether training generators on music is legal, and outcomes could change what's allowed. Check current news before you build a business on AI-generated music.

> [!WARNING]
> **"Commercially licensed" is not "risk free."** A paid plan gives you contract rights from the tool maker. It doesn't make an output immune to a third party's claim if it closely resembles their work, and it doesn't override platform rules. Human authorship and honest disclosure are your best protection.

> **Try It Yourself (10 mins):** Pick one platform where you'd share your work (Spotify via a distributor, YouTube, Steam, an art site). Find its AI policy page and write down: is AI allowed, what must be disclosed, and where in the upload flow you disclose it.

---

### 36. Creating Responsibly: Artists, Voices, Likeness and Characters

Most of the ethics of creative AI fit in one sentence: **don't use the tools to take something from a specific person that they didn't agree to give.** The rest is detail.

#### Don't imitate living artists by name

Prompting "a song in the style of [famous singer]" or "a figure in the style of [named illustrator]" is the most common misuse. Most tools block it, it can create legal risk (especially around voice), and it directly competes with the person whose work trained your intuition. Describe the **ingredients** instead: genre, era, instrumentation, vocal timbre, line weight, palette. You'll get something more original, and you'll learn more about what you actually like.

#### Voices need consent

A voice is part of a person's identity. Suno's terms allow Voice models only of your own voice; most voice tools require consent for cloning. Several US states protect voice and likeness by law; Tennessee's ELVIS Act (2024), for example, explicitly covers AI imitation of a person's voice. Never clone a friend, teacher, celebrity or client without clear, written consent for that specific use, and never use a cloned voice to deceive.

#### No likenesses of real people

Don't generate songs, images or models that depict real, identifiable people (classmates, celebrities, politicians) without their consent, and never in sexual, defamatory or deceptive contexts. Depending on where you are, this can violate right-of-publicity laws, harassment laws and the platform's rules, and it can do real harm to the person.

#### No trademarked or copyrighted characters

Generators can produce very convincing versions of famous cartoon characters, game mascots and logos. Don't use them in anything you publish or sell: characters and logos are protected by copyright and trademark, and "the AI made it" is not a defense. Make your own characters. (Pip exists because Priya drew Pip.)

#### Disclose honestly

Where a platform, contest, class or client asks whether you used AI, tell the truth, with specifics ("music generated with Suno, lyrics and mix by me"). Even where no one asks, crediting the tools in your notes or credits is good practice and builds trust with your audience. Don't enter AI-generated work in competitions that forbid it, and don't present it as hand-made.

#### Be a good neighbor

- **Don't flood platforms.** Mass-uploading lightly varied AI tracks or models is spam, and platforms now filter it.
- **Support human artists.** Commission illustrators, hire session players, buy music. AI tools are best as a supplement to a creative community, not a replacement for one.
- **Be honest with yourself about the cost.** Every generation uses data-center compute and energy. Planning before you generate (Section 4) is both cheaper and kinder.
- **Respect communities' rules.** Some art and music communities don't want AI work at all. Respect that.

> [!TIP]
> **The newspaper test.** Before publishing, imagine the person most affected by your piece (the artist whose style you described, the person whose face or voice appears, the community you're posting in) reading a newspaper story about exactly how you made it. If that story would upset them for good reason, change the piece.

> **Try It Yourself (5 mins):** Rewrite this prompt without naming anyone: "a sad song like [famous pop star] with [famous producer]'s production." Use genre, era, tempo, instrumentation and vocal description. Is your version more specific than the original?

---

### 37. "The AI Won't Give Me What I Want": A Troubleshooting Playbook

When results go wrong, resist rerolling. Work out *which* problem you have, then apply the smallest fix. This table covers the common ones.

#### First: the three questions

1. **Is the input clear?** (A vague prompt, a cluttered reference image, lyrics that don't scan.)
2. **Is this the right tool or mode?** (Text-to-3D for a specific character; a detail model for a game character; Simple mode for your own lyrics.)
3. **Is it a generation problem or a finishing problem?** (A muddy mix or a wrong scale is a finishing job, not a regenerate job.)

#### Music

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Style drifts away from the prompt | Prompt too long or conflicting; Weirdness high | Shorten to the 6 ingredients; lower Weirdness; move "don'ts" to Exclude |
| Lyrics mangled or skipped | Dense lines, uneven syllables, rare words | Even out syllables; simplify words; spell phonetically; fix one line with a lyric edit |
| Sections in the wrong order, chorus missing | Untagged or overstuffed lyrics | Tag every section on its own line; fewer words per section; extend to add the missing part |
| Abrupt ending | The model ran out of song | Add `[Outro]` and `[End]` tags; extend from before the end; or fade in the DAW |
| Muddy or harsh mix | Generated mix balance | Get stems; high-pass at 30–40 Hz; cut 2–5 kHz harshness; de-ess vocals; lower busy parts |
| Too quiet or too loud vs. other tracks | No loudness target | Normalize to about −14 LUFS for streaming, −16 to −20 for game and web |
| Loop clicks or stumbles | Cut off the bar line; waveform jump | Cut on bars at the known BPM; crossfade 20–50 ms (`make_loop.py`) |
| Sounds like a specific real artist | Style overfit or artist-like prompt | Remove anything artist-adjacent; change era or instrumentation; don't release it |

#### 3D generation

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Shape doesn't match the design | Text-to-3D guessing; single view | Use image-to-3D with your own drawing; add side/back views (multi-view) |
| Back of the model is wrong | Single-view guess | Multi-view input; or Mesh Edit/regenerate that region |
| Melted hands, fused fingers, blobby details | Fine detail beyond the model's resolution | Simplify the design (mitten hands); higher-detail model; sculpt fixes in Blender |
| Prop fused into the hand | Drawn touching | Redraw with a gap; generate the prop separately; parent it to a bone |
| Thin parts missing or broken | Below the model's resolution | Thicken them in the drawing; repair in Blender |
| Shadows or highlights painted on | Lighting baked into the texture | Regenerate texture with PBR on; even lighting in the input image; paint out |
| Visible texture seams | UV seams in view; mismatched texture edges | Retexture; paint across the seam in Texture Paint; rotate the seam out of view |
| Way too many polygons | Detail model, no remesh | Remesh to a target; Decimate in Blender; use a clean-topology model |
| Won't rig or deforms badly | Posed mesh, messy topology, fused limbs | Generate in T/A pose; clean-topology model; rig the remeshed version |

#### Cleanup, scale and printing

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Model is giant, tiny or floating | Arbitrary export scale; origin elsewhere | Apply transforms; set dimensions; origin to bottom center (Section 22) |
| Slicer says "non-manifold" or "errors" | Holes, internal faces, flipped normals | Merge by distance; recalculate normals; fill holes; voxel remesh |
| Little spaghetti blobs mid-air | Floating fragments | Select connected body, invert, delete the rest |
| Thin part snapped or never printed | Below minimum wall thickness | Thicken past ~1–1.2 mm (FDM); split and print the part separately |
| Ugly support scars on the face | Orientation | Reorient so the face points up or sideways; tree supports; split the model |
| Print came off the plate | Small contact area | Flat base; brim; clean the plate |
| Resin print hollow with cracks or cupping | No drain/vent holes | Add drain holes near the plate side; re-slice |
| Engine character faces backward | Axis convention | Rotate 180° in Blender, apply, re-export |
| Web page model loads slowly | Big GLB | Decimate; 1K–2K textures; Draco; poster image |

#### Credits and plans

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Out of credits mid-project | Rerolling instead of editing; no plan | Write the brief; edit instead of regenerating; batch fewer variants per change |
| Can't download / download limit reached | Plan download allowance (Suno) or free-tier limits (Meshy) | Plan downloads; download only finals; check add-on options |
| Can't use it commercially | Made on a free tier | Regenerate on a paid plan; keep your own lyrics and drawings so redoing is quick |
| A feature disappeared or renamed | Model/version change | Check the release notes and help center; old models are retired often |

> [!NOTE]
> **When to stop.** If four focused batches haven't produced something close, the problem is almost always the brief or the input, not luck. Go back to Section 4, or make the hard part by hand: sing the line, draw the hand, sculpt the handle.

> **Try It Yourself (10 mins):** Take your worst result from this guide's exercises and diagnose it with the three questions and the tables above. Write the symptom, your guess at the cause, and the smallest fix. Then try just that fix.

---

## Appendix A: The "Pro Enough" Creating with AI Cheat Sheet

Print this section and keep it next to your keyboard. Section numbers point back to the full explanation.

### The Creative Loop (§4)

| Step | Ask yourself | Output |
| --- | --- | --- |
| Intent | Who, where, constraints, what "good" means | A one-page brief |
| Prompt + references | What can I make myself (sketch, hum, photo)? | Prompt text and input files |
| Generate many | Am I changing one variable at a time? | 2–4 candidates per variant |
| Select | Does it meet the brief, not just "is it cool"? | 1–2 keepers, notes on why |
| Edit in tool | What's the smallest fix? | Edited take or model |
| Finish | What does the DAW, Blender or slicer need? | Final files |
| Ship + log | What's human, what's AI, what plan was I on? | Credits and a making-of note |

### Suno Quick Reference (§7–§13)

| You want to… | Do this | Note |
| --- | --- | --- |
| Control the sound | Styles: genre, era, BPM, instruments, mood, vocals | Comma-separated, 1–2 lines |
| Avoid something | Put it in **Exclude** | Don't write "no X" in Styles |
| Control structure | Tags on their own lines: `[Intro]` `[Verse]` `[Pre-Chorus]` `[Chorus]` `[Bridge]` `[Outro]` `[Instrumental]` `[End]` | Tags are suggestions, not commands |
| More or less adventurous | Weirdness slider up / down | Change one slider at a time |
| Fix one word or line | Lyric edit / single-line edit | Cheaper than a new batch |
| Change one section | Section edit (v6) | Keeps the rest |
| Make it longer | Extend from a point | Add tags for what comes next |
| New style, same song | Cover | Good for alternate versions |
| Cleaner sound | Remaster | Controls how far it drifts |
| Mix it yourself | Get stems | Paid plans |
| Use commercially | Paid plan + download within allowance | Free = personal use only |

### Song Math (§8, §11)

| Quantity | Formula | Example |
| --- | --- | --- |
| Seconds per bar (4/4) | 240 / BPM | 100 BPM → 2.4 s |
| Loop length | bars × 240 / BPM | 8 bars at 100 BPM → 19.2 s |
| Song length | total bars × 240 / BPM | 64 bars at 100 BPM → 2 min 34 s |

### Loudness Targets (§13)

| Destination | Integrated loudness | True peak |
| --- | --- | --- |
| Streaming release | about −14 LUFS (Spotify's default normalization) | below about −1 dBTP |
| Web page music | −14 to −16 LUFS | below −1 dBTP |
| Game or background music | −16 to −20 LUFS | below −1 dBTP |

### 3D Input and Model Choice (§16–§19)

| Situation | Input | Model type |
| --- | --- | --- |
| Exploring ideas, generic props | Text | Fast/cheap draft model |
| A specific character you drew | Image (your art) | Detail model |
| Back and sides must be right | 2–4 views (turnaround) | Multi-view |
| Game character to rig and animate | Image or multi-view, T/A pose | Clean-topology model (Meshy Smart Topology, Tripo smart mesh) |
| 3D print | Image or multi-view, flat base | Detail model, no texture needed |

### Polycount Ballparks (§14, §19)

| Destination | Faces (rough) |
| --- | --- |
| Mobile game character | 2,000–10,000 |
| PC/console game character | 10,000–30,000 |
| Web viewer / AR | 10,000–50,000 triangles, GLB under ~5 MB |
| 3D print | Keep the detail |

### File Formats (§20)

| Need | Format |
| --- | --- |
| Web, Godot, sharing | GLB |
| Unity/Unreal with rig and animation | FBX (or GLB via the engine's glTF importer) |
| Static mesh interchange | OBJ |
| Print, single color | STL (check mm!) or 3MF |
| Print, multicolor | 3MF |
| iPhone AR | USDZ |
| Not sure | Download GLB + FBX, convert in Blender |

### Blender Cleanup Keys (§22, Blender 5.x)

| Job | Where / shortcut |
| --- | --- |
| Import | File > Import > glTF 2.0 / FBX / OBJ / STL |
| Join objects | Ctrl+J |
| Apply transforms | Ctrl+A > All Transforms |
| Edit Mode / select all | Tab / A |
| Merge duplicate vertices | Mesh > Clean Up > Merge by Distance |
| Recalculate normals | Shift+N (Recalculate Outside) |
| See inside-out faces | Overlays > Face Orientation (red = inside) |
| Select connected / invert | Ctrl+L / Ctrl+I |
| Find holes and bad edges | Select > Select All by Trait > Non Manifold |
| Fill holes | Mesh > Clean Up > Fill Holes, or F on a boundary loop |
| Reduce polycount | Decimate modifier; Remesh modifier (Voxel) for prints |
| Thicken a part | Alt+S (Shrink/Fatten) |
| Cut flat | Mesh > Bisect |
| Unwrap | U > Smart UV Project |
| Set size | N panel > Item > Dimensions |
| Origin | Object > Set Origin > Origin to 3D Cursor |
| Run a script headless | `blender -b --factory-startup --python script.py -- args` |

### Print Checklist (§23)

| Check | Target | Done? |
| --- | --- | --- |
| Non-manifold edges | 0 | |
| Floating fragments | None | |
| Normals | All outward | |
| Size in slicer | Matches intended mm | |
| Thinnest part | ≥ ~1–1.2 mm FDM, ≥ ~0.5–1 mm resin | |
| Base | Flat, enough contact; brim if small | |
| Overhangs past ~45° | Supported or reoriented | |
| Resin: hollowed? | Drain holes near plate side | |
| Fragile parts | Split with pegs (~0.2 mm clearance FDM) | |
| Test print | Small or critical part first | |

### Rights Quick Check (§34–§36)

| Question | If "no" or "not sure" |
| --- | --- |
| Was I on a plan that allows commercial use when I made (and downloaded) it? | Personal use only |
| Did I meet the license conditions (e.g., CC BY attribution)? | Add the attribution |
| Did I own or have rights to every input? | Don't publish |
| Is it free of real artists' names, cloned voices, real people and famous characters? | Don't publish |
| Have I disclosed AI use where the platform asks? | Disclose before publishing |
| Do I have a log and a making-of note? | Write one now |

### Launch Checklist (Part 5)

| Item | Done? |
| --- | --- |
| Brief written; budget and cancel dates set | |
| Own references made (drawings, melody, photos) | |
| Theme: lyrics written, take chosen, fixes made, downloaded (WAV + stems) | |
| Theme mixed; masters at −14 and −18 LUFS | |
| Loop: cut on bars, crossfaded, tested for 3 minutes | |
| 3D: fair comparison scored; models chosen | |
| Cleanup report clean; GLB < 5 MB; STL at correct mm | |
| Test print passed; figurine printed and finished | |
| Page: poster, `alt` text, click-to-play audio, tested on a phone | |
| Credits and AI disclosure written; terms snapshots saved | |
| Subscriptions canceled after final downloads | |

---

## Appendix B: The "Pro Enough" Glossary

### Numbers

- **3D Print Toolbox:** A free Blender extension that checks meshes for printing problems (non-manifold edges, thin walls, overhangs) and reports volume.
- **3MF (3D Manufacturing Format):** A modern 3D-printing file format that stores units, colors and materials along with the mesh.
- **4/4 time:** Four beats per bar; the meter of most popular music.

### A

- **A-pose / T-pose:** Neutral character poses with arms angled down (A) or straight out (T), used for rigging.
- **Albedo:** Another name for a base color texture.
- **Ambient occlusion (AO):** A texture or effect that darkens crevices where light is blocked.
- **AMS (Automatic Material System):** Bambu Lab's filament changer for multicolor FDM printing; similar systems exist from other makers.
- **API (Application Programming Interface):** A way for programs to use a service directly, such as Meshy's or Tripo's REST APIs.
- **Apply transforms:** Baking an object's scale, rotation and position into its vertex data in Blender.
- **AR (Augmented Reality):** Placing 3D content into a live camera view of the real world.
- **AR Quick Look:** Apple's built-in AR viewer for USDZ files on iPhone and iPad.
- **Armature:** Blender's name for a skeleton made of bones.
- **Attribution:** Crediting a creator or tool as a license requires (for example under CC BY 4.0).
- **Audacity:** A free, open-source audio editor; version 4 was released in September 2026.
- **Auto-rigging:** Automatically fitting a skeleton and skin weights to a mesh.

### B

- **Bake / baking:** Transferring detail or lighting from one model or setup into a texture, such as a high-poly model's detail into a normal map.
- **Bambu Studio:** Bambu Lab's free slicer.
- **Bar (measure):** A group of beats; four beats in 4/4 time.
- **Base color:** The texture holding a surface's color without lighting.
- **Batch:** A set of generations from one prompt variant.
- **Believe:** A music company named by Suno as a v6 development partner.
- **Bisect:** A Blender tool that cuts a mesh along a plane.
- **Blender:** Free, open-source 3D software for modeling, sculpting, texturing, rigging, rendering and export; 5.3 is current, 5.2 is LTS (December 2026).
- **BMG:** A music company named by Suno as a v6 development partner.
- **Boundary edge:** An edge used by only one face; a sign of a hole.
- **BPM (Beats Per Minute):** Tempo.
- **Bridge:** A contrasting song section before the final chorus.
- **Brim:** Extra flat material printed around a part's base to help it stick to the build plate.

### C

- **CC BY 4.0 (Creative Commons Attribution 4.0):** A license allowing reuse, including commercial use, with attribution; Meshy's free-tier license.
- **CD Baby:** A music distributor.
- **Chitubox:** A popular resin-printing slicer.
- **Chord progression:** A repeating sequence of chords, such as C–Am–F–G.
- **Chorus:** The repeated, central section of a song that carries the hook.
- **Content ID:** YouTube's system for matching uploads against registered reference audio and video.
- **Copyright Office (U.S.):** The federal office that registers copyrights and publishes guidance, including its 2025 AI reports.
- **Cover (Suno):** Re-performing an existing song's melody and structure in a new style.
- **Credits:** The metered allowance hosted generators charge per operation.
- **Crossfade:** Fading one sound out while another fades in, used to hide loop seams and edits.
- **Cura:** UltiMaker's free FDM slicer.
- **Custom mode (Suno):** The mode with separate Styles, Lyrics and Exclude fields.
- **Custom Models (Suno):** Models trained on your own uploads (paid plans, introduced with v5.5).
- **Cycles:** Blender's path-tracing render engine, also used for baking.

### D

- **D.C. Circuit:** The U.S. Court of Appeals for the D.C. Circuit, which decided *Thaler v. Perlmutter*.
- **DAW (Digital Audio Workstation):** Software for recording, editing and mixing audio, such as REAPER or GarageBand.
- **dBTP (decibels True Peak):** A measurement of a signal's actual peak level, including peaks between samples.
- **DDEX (Digital Data Exchange):** The music industry's metadata standard, which now includes AI-disclosure fields.
- **Decimate:** Reducing a mesh's polygon count; also Blender's modifier for it.
- **De-esser:** An audio effect that reduces harsh "s" sounds.
- **Diffusion model:** A generator that creates output by removing noise step by step, guided by a prompt.
- **Distributor:** A service that delivers your music to streaming platforms (DistroKid, TuneCore, CD Baby and others).
- **DistroKid:** A music distributor.
- **Downbeat:** The first beat of a bar.
- **Draco:** A mesh-compression format supported by glTF, Blender's exporter and `<model-viewer>`.
- **Drain hole:** A hole in a hollow resin print that lets uncured resin escape.
- **Dynamics:** Variation between loud and soft in music.

### E

- **Edge:** A line connecting two vertices in a mesh.
- **ElevenLabs:** A company offering AI voice, sound-effect and music generation.
- **ELVIS Act:** A 2024 Tennessee law protecting individuals' voice and likeness, including against AI imitation.
- **Emission map:** A texture marking which parts of a surface glow.
- **Exclude (Suno):** A field listing elements you don't want in a song.
- **Extend (Suno):** Continuing a song from a chosen point.

### F

- **Face:** A polygon (triangle, quad or n-gon) in a mesh.
- **Face Orientation:** A Blender overlay that highlights inward (flipped) faces in red while leaving outward faces uncolored (in Blender 4.4 and 5.x; older versions tinted outward faces blue).
- **FBX (Filmbox):** Autodesk's 3D format, widely used for rigged and animated models in game engines.
- **FDM (Fused Deposition Modeling):** 3D printing by extruding melted plastic filament.
- **Firefly:** Adobe's family of generative image tools.

### G

- **GAN (Generative Adversarial Network):** An earlier generative model design using two competing networks.
- **GarageBand:** Apple's free DAW for Mac, iPhone and iPad.
- **Git LFS (Large File Storage):** A Git extension for versioning large binary files like audio and models.
- **GLB:** The single-file binary form of glTF 2.0.
- **glTF (GL Transmission Format):** An open standard 3D format for meshes, PBR materials, rigs and animation.
- **glTFast:** Unity's package for importing glTF files.
- **Godot:** A free, open-source game engine; 4.7 is the current stable line (December 2026).
- **GPU (Graphics Processing Unit):** The processor that runs both 3D graphics and AI models.
- **Guidance / style influence:** A setting controlling how literally a generator follows the prompt.

### H

- **H series (Tripo):** Tripo's high-detail model family (for example H3.1).
- **High-pass filter:** An audio filter that removes frequencies below a cutoff, such as rumble.
- **Hook:** The catchiest, most memorable part of a song.
- **Hunyuan3D:** Tencent's open-weight 3D generation models, with their own license terms.

### I

- **Image-to-3D:** Generating a 3D model from a single picture.
- **Instrumental:** Music with no vocals.
- **Interchange:** Unreal Engine's asset import framework, which handles FBX and glTF.
- **Intro / Outro:** A song's opening and closing sections.
- **Isopropyl alcohol (IPA):** The flammable alcohol commonly used to wash resin prints.

### K

- **Key (major/minor):** The tonal center of music; major tends to sound bright, minor darker.
- **Krita / GIMP / Photoshop:** Image editors (the first two free and open source).

### L

- **Latent space:** A compressed representation in which many generators do their work before decoding to pixels, audio or geometry.
- **Layer height:** The thickness of each printed layer; smaller is smoother and slower.
- **Loop:** Music designed to repeat seamlessly.
- **Loose geometry:** Vertices or edges not attached to any face.
- **LTS (Long-Term Support):** A software release maintained with fixes for an extended period.
- **LUFS (Loudness Units relative to Full Scale):** The standard measure of perceived loudness used for normalization.

### M

- **Manifold / watertight:** A mesh that encloses a volume: every edge shared by exactly two faces, no holes.
- **Mashup:** Combining elements of several songs into one.
- **Maya:** Autodesk's professional 3D animation software.
- **Merge by Distance:** A Blender cleanup operation that welds vertices closer than a threshold.
- **Mesh:** A 3D surface made of vertices, edges and faces.
- **Mesh Edit (Tripo):** Regenerating a selected region of a model while keeping the rest.
- **Meshy:** A hosted AI 3D generator (text, image and multi-view to 3D) with texturing, remeshing, rigging, animation and print tools.
- **Meshy 6 Lite / 7.1 / 7.5:** Meshy geometry models; 7.5 was the newest in December 2026.
- **Meshy N1:** Meshy's texture model for stylized, low-poly game assets.
- **Meshy T2.5 (Smart Topology):** Meshy's model for clean, game-ready low-poly meshes.
- **Metallic map:** A texture marking which parts of a surface are metal.
- **Midjourney:** A hosted image generator.
- **Mixamo:** Adobe's online auto-rigging and animation service, a common FBX skeleton convention.
- **MMU (Multi-Material Unit):** Prusa's filament changer for multicolor printing.
- **`<model-viewer>`:** Google's open-source web component for displaying 3D models; 4.4 is current.
- **MP3 / WAV / OGG Vorbis:** Audio formats: compressed (MP3, OGG) and uncompressed (WAV).
- **MSLA / SLA:** Resin printing that cures layers with a masked LCD light source (MSLA) or a laser (SLA).
- **Multi-view:** Generating 3D from several views of the same object.

### N

- **Non-manifold:** Mesh geometry that can't enclose a volume, such as holes or edges shared by three faces.
- **Normal:** The direction a face points; defines its outside.
- **Normal map:** A texture that fakes small surface bumps by altering lighting.
- **Normalization (loudness):** Streaming services adjusting playback level so tracks sound equally loud.

### O

- **OBJ:** A simple, universal 3D format for static meshes with UVs and basic materials.
- **Open-weight model:** A model whose trained weights are published to download and run locally, under its own license.
- **OrcaSlicer:** A free, open-source FDM slicer.
- **Origin (pivot):** The point an object rotates and scales around.
- **Overhang:** Part of a print that extends out over empty space.

### P

- **P series (Tripo):** Tripo's "smart mesh" models aimed at clean, production-friendly topology (P1.0, P2.0).
- **PBR (Physically Based Rendering):** A material standard using maps like base color, roughness, metallic and normal.
- **Peg and hole:** Simple alignment joints for gluing split prints together.
- **Persona (Suno):** A saved vocal character and style from one of your songs, reusable on new songs.
- **Poly Haven:** A free library of public-domain 3D models, textures and HDRIs.
- **Polycount:** The number of faces in a mesh.
- **Poster (`<model-viewer>`):** An image shown while a 3D model loads.
- **Pre-chorus:** A short section that builds tension into the chorus.
- **PreForm:** Formlabs' resin-printing slicer.
- **Preview / refine (Meshy API):** Generating an untextured mesh first, then texturing it in a second task.
- **Principled BSDF:** Blender's main PBR material shader.
- **Prompt:** The text instructions given to a generator.
- **PrusaSlicer:** Prusa Research's free, open-source slicer.

### Q

- **Quad:** A four-sided face, preferred for animation and editing.

### R

- **REAPER:** A full-featured DAW with a 60-day evaluation and an inexpensive personal license.
- **Remaster (Suno):** Re-rendering an existing song with a newer model.
- **Remesh / retopology:** Rebuilding a mesh's faces into a cleaner layout, often at a target polycount.
- **Resin printing:** 3D printing by curing liquid photopolymer with light.
- **RIAA (Recording Industry Association of America):** The US record industry trade group that coordinated the 2024 lawsuits against Suno and Udio.
- **Rig:** A skeleton plus skin weights that lets a mesh be animated.
- **Right of publicity:** Legal protection of a person's name, likeness and (in many places) voice.
- **Rigify:** Blender's bundled add-on for generating character rigs.
- **Roughness map:** A texture describing how matte or glossy a surface is.
- **Runway:** A company offering AI video generation and editing.

### S

- **Sampling:** Reusing a piece of existing audio (a riff, a beat) as material for new music; only sample what you have rights to.
- **Seam (UV):** Where a 3D surface is cut to flatten it into UV space.
- **Seam jump:** The step between a loop's last and first samples; a large one clicks.
- **Section edit (Suno):** Changing one section of a song with a plain-language instruction while keeping the rest (v6).
- **Section tags:** Bracketed labels like `[Chorus]` in Suno's lyrics field.
- **Seed:** The number that sets a generation's random starting point.
- **Shell:** A connected piece of a mesh; a model may contain several.
- **Simple mode (Suno):** The mode that takes a single description and writes lyrics for you.
- **Skin weights:** How strongly each vertex follows each bone of a rig.
- **Slicer:** Software that turns a 3D model into layer-by-layer printer instructions.
- **Smart Topology (Meshy):** Meshy's clean, low-poly generation models.
- **Spotify:** A music streaming service with published AI-music policies (impersonation, spam, DDEX disclosures).
- **Steam:** Valve's PC game store, which asks developers to disclose AI-generated content.
- **Stems:** Separate tracks (vocals, drums, bass, etc.) split from a mix.
- **STL (stereolithography format):** The universal 3D-printing format: triangles only, no units or color.
- **Suno:** A hosted AI song generator; v6, v6-wild and v6-mini were its models in December 2026.
- **Suno Studio:** Suno's multitrack, DAW-style editor (Premier and higher plans).
- **Supports (tree supports):** Temporary printed structures that hold up overhangs; tree supports branch from few contact points.

### T

- **Text-to-3D:** Generating a 3D model from a text description.
- **Texture:** An image mapped onto a 3D surface.
- **Texture Paint:** Blender's mode for painting directly on a model's texture.
- **Thaler v. Perlmutter:** The case holding that a work created solely by AI can't be registered for US copyright; the Supreme Court declined review in March 2026.
- **three.js:** A JavaScript 3D library that `<model-viewer>` is built on.
- **Token:** A chunk of text, audio or image data that a transformer processes.
- **Topology:** How a mesh's faces are arranged.
- **Training:** Adjusting a model's weights on example data.
- **Transformer:** A neural network architecture that processes sequences of tokens with attention.
- **TRELLIS:** Microsoft's open-weight 3D generation model, with its own license terms.
- **Tripo / Tripo Studio:** A hosted AI 3D generator and its web app, with segmentation, retopology, rigging, animation and export tools.
- **True peak:** See dBTP.
- **TuneCore:** A music distributor.
- **Turnaround sheet:** Drawings of a character from front, side and back at the same scale.

### U

- **Udio:** An AI music generator that settled with Universal and Warner in 2025 and is rebuilding as a licensed platform.
- **Unity / Unreal Engine:** Widely used commercial game engines.
- **Universal, Sony, Warner:** The three major record companies.
- **USD / USDZ (Universal Scene Description):** Pixar's scene format; USDZ is its packaged form used for Apple AR.
- **UV / UV map:** 2D coordinates that map a texture onto a 3D surface.

### V

- **Veo:** Google's AI video generation model.
- **Verse:** The song section that tells the story; its melody repeats while its lyrics change.
- **Vertex:** A point in 3D space; the corners of mesh faces.
- **Voices (Suno):** A model of your own singing voice (paid plans, introduced with v5.5).
- **Voxel remesh:** Rebuilding a mesh from a 3D grid of small cubes; produces a watertight solid but discards UVs.

### W

- **Watermark / metadata (audio):** Information a tool embeds in output files to identify their origin; Suno's terms forbid removing it.
- **WebP:** A compact web image format, good for poster images.
- **Weights:** The learned numbers inside a neural network.
- **Weirdness (Suno):** A slider controlling how far generations stray from typical results.

### Y

- **YouTube:** Google's video platform, which requires disclosure of realistic synthetic content and lets music partners declare AI use.

---

## Appendix C: Where to Learn More

### Official Docs and Help (Check These First; They Change Monthly)

- **Suno Help Center (help.suno.com)** and **suno.com/pricing**: plans, features, sliders, stems, and the current terms at suno.com/terms.
- **Meshy Docs (docs.meshy.ai)**: credit costs, models, changelog and API reference; **meshy.ai/pricing** for plans and licenses.
- **Tripo (tripo3d.ai)**: product documentation, pricing, terms and the developer platform for the API.
- **Blender Manual (docs.blender.org)**: the authoritative reference for every tool in Section 22, including baking and the Python API.
- **Godot Docs (docs.godotengine.org)**: importing 3D scenes and audio, with a beginner 3D game tutorial.
- **modelviewer.dev**: `<model-viewer>` documentation, examples and an interactive editor.
- **Audacity Manual** and the **REAPER User Guide**: the honest way to learn your DAW.
- **U.S. Copyright Office, copyright.gov/ai**: the Copyright and AI reports and registration guidance for works containing AI material.
- **Spotify for Artists** and **YouTube Help**: loudness normalization, AI policies and disclosure settings.

### Books Worth Your Shelf

- **Pat Pattison, *Writing Better Lyrics* (Writer's Digest Books):** The best practical book on making lyrics singable; directly useful for Section 10.
- **Mike Senior, *Mixing Secrets for the Small Studio* (Routledge):** Mixing explained for people without expensive rooms or gear.
- **Michael Hewitt, *Music Theory for Computer Musicians* (Course Technology):** Theory taught in DAW terms, for people who don't read notation.
- **Jason van Gumster, *Blender For Dummies* (Wiley):** A gentle, complete introduction to Blender's interface and modeling.
- **Richard Williams, *The Animator's Survival Kit* (Faber & Faber):** The classic on movement and timing, worth it the moment you animate a rigged character.
- **Liza Wallach Kloski and Nick Kloski, *Getting Started with 3D Printing* (Make Community):** A practical, approachable start on printers, materials and design for printing.
- **Austin Kleon, *Steal Like an Artist* (Workman):** A short book about influence versus copying; a healthy frame for working with generators.

### Free Sites and Practice Resources

- **Learning Music by Ableton (learningmusic.ableton.com):** Free, interactive lessons on beats, chords and song structure in your browser.
- **Hooktheory:** Visual explanations of chord progressions and melodies in popular songs.
- **Poly Haven (polyhaven.com):** Public-domain textures, HDRIs and models for practicing materials and lighting.
- **Kenney (kenney.nl):** Free, public-domain (CC0) game assets for testing engines and scale.
- **Blender Studio (studio.blender.org):** Courses and production files from the Blender team.
- **Printables (printables.com):** A large 3D-print model community with print settings and makes to learn from.

### YouTube Channels

- **Blender Guru:** The famous beginner "donut" series and clear lighting and material lessons.
- **Grant Abbitt:** Patient, beginner-friendly Blender modeling, especially low poly and game assets.
- **CG Cookie:** Structured Blender lessons on modeling, rigging and texturing.
- **CNC Kitchen:** Careful, test-driven 3D printing engineering (strength, walls, infill).
- **Maker's Muse:** Practical 3D printing design tips and honest printer advice.
- **Andrew Huang:** Creative music production and sound design, with lots of "make music from anything" inspiration.

### Communities

- **Blender Artists (blenderartists.org)** and **Blender Stack Exchange:** Answers for specific Blender problems.
- **r/blender, r/3Dprinting, r/WeAreTheMusicMakers:** Large, generally helpful communities. Check each one's rules on AI-generated work before posting it.
- **Suno, Meshy and Tripo Discord servers:** Feature announcements first, plus prompt sharing and support.
- **Your local makerspace or library:** Printers, people who know them, and often free workshops.

### Sibling Pro Enough Guides

- **The "Pro Enough" Guide to Sketching, Drawing & Painting:** Draw better references and turnaround sheets for image-to-3D.
- **The "Pro Enough" Guide to Digital Photography:** Shoot clean reference photos and understand light and color.
- **The "Pro Enough" Guide to JavaScript:** Go beyond the launch page with events, the DOM and three.js.
- **The "Pro Enough" Guide to Building LLMs:** How transformers and training actually work, under the hood.
- **The "Pro Enough" Guide to Git & GitHub:** Version your project, including large assets with Git LFS.

### One Final Rule of Being "Pro Enough"

The generator is the fastest collaborator you'll ever have and the least responsible one. It doesn't know what you're making, who it's for, or what it owes anyone. You do. Bring the intent, make the references, do the finishing, tell the truth about how you made it, and the tools become exactly what they should be: a way to make more of *your* ideas real.
