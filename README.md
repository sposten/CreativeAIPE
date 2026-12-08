# CreativeAIPE — The "Pro Enough" Guide to Creating with AI: Music, 3D Models & More

A friendly, practical, zero-gatekeeping guide to making music and 3D models with generative AI, featuring **Suno**, **Meshy** and **Tripo**, and to finishing that work in real tools (a DAW, Blender, a slicer, a game engine and the web) with the rights and ethics straight.

## Files in This Repository

- **[`pro-enough-creative-ai-guide.md`](pro-enough-creative-ai-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, and exercises).
- **[`pro-enough-creative-ai-guide.html`](pro-enough-creative-ai-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-creative-ai-guide.pdf`](pro-enough-creative-ai-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.
- **[`code/`](code/)** — Small, tested helpers: `make_stand_in.py` (a deliberately flawed practice model, built in Blender), `cleanup.py` (Blender cleanup, health report and GLB/STL export), `make_loop.py` (turn an instrumental into a seamless loop), and `site/index.html` (the `<model-viewer>` launch page).

## What's Inside

1. **Part 1: How Creative AI Actually Works** — Why create with AI (and a 90-second history), diffusion and transformers in plain English, seeds, variation and credits, the creative loop (intent, prompt, generate many, select, edit, finish), the December 2026 landscape, and setting up a free finishing studio.
2. **Part 2: Making Music with Suno** — Suno's v6 models, plans and credits; song structure for non-musicians; style prompts; writing your own lyrics with section tags; instrumentals and seamless game loops; extend, cover, remaster, section edits, personas and stems; finishing in a DAW with loudness targets.
3. **Part 3: Making 3D Models with Meshy and Tripo** — Meshes, polycount, topology, normals, watertight geometry and UVs; PBR textures; text vs. image vs. multi-view input; Meshy and Tripo models, workflows, plans and licenses; remeshing, rigging and animation; file formats (GLB, FBX, OBJ, STL, 3MF, USDZ); and a protocol for comparing generators fairly.
4. **Part 4: Finishing** — The Blender cleanup pipeline (with a script and health report), 3D printing AI models (FDM vs. resin, walls, supports, splitting, multicolor, resin safety), game engines (Godot, Unity, Unreal), and `<model-viewer>` on the web.
5. **Part 5: Priya's Mascot Launch** — A running scenario in eight sections: the brief and budget, a theme song, a title-screen loop, the same mascot generated in Meshy and Tripo and compared, Blender cleanup, printing a figurine, a launch page with music and a 3D model, and a retrospective on cost, time and what was human.
6. **Part 6: Rights, Ethics and Troubleshooting** — Who owns what on free vs. paid plans, the U.S. Copyright Office's 2025 position on human authorship, platform disclosure rules and Content ID, the label lawsuits in general terms, creating responsibly (artists, voices, likeness, characters), and "The AI won't give me what I want": a troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Creating with AI Cheat Sheet (the loop, Suno reference, song math, loudness, 3D input choice, polycounts, formats, Blender keys, and printable print and launch checklists).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (official docs, books, free practice sites, YouTube channels, communities, and sibling guides).

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-creative-ai-guide.md
```

Regenerate the figures with `python3 figures/make_figures.py` (no dependencies). The Blender scripts run headless with `blender -b --factory-startup --python code/<script>.py -- <args>`; `make_loop.py` runs with `uv run --with numpy python code/make_loop.py`.

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome, especially when a vendor changes its plans, models or terms. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-creative-ai-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
