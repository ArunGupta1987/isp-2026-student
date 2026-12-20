# REA and 3D websites: study it, inside the law, make it yours

**The lecture in one line:** we study how Bruno Simon's 3D portfolio works, with REA and three small questions, learn the rules
that keep a future company safe, then build our own 3D scene for the Scam Spotter in a separate session that never sees his code.
About 80 minutes, at a slow pace.

**One paper trail runs through it,** and one more step turns green after each part:
**permission, evidence, recipe, our build, record.**

**Why this site, and not igloo.inc.** Bruno Simon published his 2019 portfolio's code under the MIT licence
(github.com/brunosimon/folio-2019, live at 2019.bruno-simon.com). igloo.inc is a company's site: its code is not published and we
found no terms page, only the words "Rights Reserved". In class it is shown in the browser only, and never opened with REA.

## Read this first: four honest findings from the rehearsal

1. **On published code, REA adds less than its name suggests.** REA read the site's 46 code files in under a minute, listed every
   outside library and said what it could not prove. The answers to "how does the car move?" and "why does it look so soft?" came
   from Claude opening the files. REA matters most on code that is squeezed or hidden, which is usually code you may not open.
   Slide 51 says this to the class.
2. **REA's first download is slow.** It took more than six minutes on our laptop. Install it before class.
3. **Install REA from an ordinary terminal, not from inside the Claude app.** On this laptop the Claude app is the Microsoft Store
   version. Inside it, REA's setup refused to plan anything (it answered `needs_human`), because the app keeps downloads in its own
   private storage. REA's own advice is to install from a terminal that the app did not start.
4. **Point REA at the folder `folio-2019/src`,** not at the whole copy. On the whole folder its first reading took nine minutes; on
   `src` it took 40 to 55 seconds.

## The legal part (slides 16 to 34)

Slides only, about 22 minutes. Walk the three questions (slide 25) twice: once with igloo.inc (browser only), once with folio-2019
(study it). Keep the tone calm: good habits, not fear.

**Please ask the university's legal office to read slides 16 to 34 once before class.** They were checked on 20 December 2026
against the texts below, and they are the class rule, not legal advice.

| Slide says | Checked against |
|---|---|
| A lawful user may watch and test a running program to learn its ideas; not reuse its code; no such rule for models, pictures, text or music | Copyright Act 1957, s.52(1)(aa) to (ad), on copyright.gov.in |
| Breaking a digital lock in order to copy: prison up to 2 years, and a fine | Copyright Act, s.65A |
| Taking files from a system without the owner's permission: compensation; prison if dishonest | Information Technology Act 2000, s.43 and s.66. Whether this reaches saving a public website's files is **untested**, so the slide only says "can happen" |
| Terms that you agreed to can be enforced | American cases (Bowers v. Baystate, 2003; Davidson v. Jung, 2005). **Untested in Indian courts**: the speaker notes say so |
| Copyright protects expression, not ideas | Copyright Act s.2(o); R.G. Anand v. Delux Films (Supreme Court, 1978) |
| An AI rewrite is still an adaptation | Copyright Act s.14 and s.2(a). No law or guidance says otherwise |
| One notice took down a Wordle copy and about 1,900 copies of it | The New York Times' notice of 6 March 2024, in github.com/github/dmca |
| A clean room is strong evidence, not a guarantee | The Compaq and Phoenix history (1984) |
| No licence means no permission | GitHub's own guide, docs.github.com, "Licensing a repository" |

## Before class (30 minutes, once)

1. **Install REA on your own laptop** with Try it 1 and 2 below, in a terminal. Students who will follow along must do the same
   before class: give them slide 36 to 39 the day before.
2. Make a new folder `C:\dev\practice-rea` (Mac: `dev/practice-rea` in your home folder) and open it in the Claude app, Code tab.
3. Do Try it 3 to 10 once yourself, with a stopwatch.
4. Open three browser tabs: `https://www.igloo.inc`, `https://2019.bruno-simon.com`, and `rehearsed-copy/mine/scene.html`
   (double-click it; it needs the internet for three.js).

**No REA on students' laptops?** The class still works. Students leave out the words "Use REA to" in Try it 4, and Claude reads
the files itself. Say so openly; finding 1 above is the reason it works.

**To reset:** delete `blueprint.md` and the folder `mine` from `practice-rea`, and start a new session. Keep `folio-2019`.

## The steps

### 1. Look before you install (slide 37)

In a terminal, not in Claude. Windows: Start menu, type `PowerShell`, press Enter. Mac: Cmd + Space, type `Terminal`, press Enter.

```text
npx -y rea-agents@latest setup --client claude_code --dry-run
```

**You should see:** a long plan, and nothing changed. Look for two names: `mcpServers.rea` (a tool connection) and
`reverse-engineer-anything` (an instructions folder). It also lists tools such as Ghidra as missing: that is fine.
**If it says `needs_human`:** type `npm install -g rea-agents`, then `rea setup --client claude_code --dry-run`.

### 2. Install REA (slide 39)

In the same terminal.

```text
npx -y rea-agents@latest setup --client claude_code --yes
```

**You should see:** the same two changes, done, and a backup of your old settings. Then close the Claude app fully and open it
again. On a Mac, if it offers to install Hopper, say no. **To remove REA later:** `npx -y rea-agents@latest uninstall`.

### 3. Get the website's code, and read its licence (slide 41)

In the Claude app, Code tab, folder `practice-rea`.

```text
Copy github.com/brunosimon/folio-2019 into this folder.
Show me the first three lines of its licence file.
```

**You should see:** `MIT License`, then `Copyright (c) 2019 Bruno SIMON`. **Ours:** about a minute; 389 files, 138 MB.

### 4. Question 1: what is it built with? (slide 44)

```text
Use REA to study folio-2019/src. Only read it.
What is this website built with?
One line for each library, with the file that shows it.
```

**You should see:** three.js (draws 3D), cannon (physics), GSAP (smooth movement), Howler (sound), Vite (packs the site), and a
small tuning panel called dat.gui. **Ours:** about three minutes, the slowest step, because REA reads the folder once.

### 5. Question 2: how does the car move? (slide 46)

```text
How does the car move, and how does the camera follow it?
Name the files and the lines. Under 10 lines.
```

**You should see, as we did:** `World/Controls.js` reads the arrow keys and W, A, S, D (lines 55 to 85, 135 and 136);
`World/Physics.js` builds an invisible box with four wheels (lines 177 to 186 and 203 to 243); `World/Car.js` copies that box's
place onto the 3D car each frame (lines 126 and 127); `Camera.js` moves 15% of the way each frame (easing 0.15, lines 22 and
94 to 96). **Ours:** one to two minutes.

### 6. Question 3: why does it look so soft? (slides 48 and 49)

First the guess (slide 48): how many lights? Then:

```text
How many real lights and real shadows does the scene use?
How does it fake the look? Under 10 lines.
```

**You should see, as we did:** no lights and no shadow maps anywhere in `src`. `Materials/Matcap.js` (line 44, `lights: false`)
colours each surface from a small picture of a lit ball; `World/Shadows.js` (lines 217 to 237) puts a flat dark patch under each
object. **Ours:** about a minute.

### 7. Write the recipe (slide 55)

```text
Write blueprint.md: the ideas we learned, in our own words.
No code and no file names from the site.
At the top: the site, its licence and today's date.
```

**You should see:** a short page of plain English. **Check aloud:** no code in it, the licence at the top. **Ours:** six ideas
(slide 56). The helper also wrote two looser ideas that it had not checked in the code; we cut them.

### Build the wall (slide 58)

In the same session, type:

```text
Make a folder mine.
Copy blueprint.md into it.
```

Then click **+** for a new session and choose the folder `mine`, inside `practice-rea`. The new session can see `blueprint.md`
and cannot see `folio-2019`.

### 8. Build our own scene (slide 59)

In the new session, in folder `mine`.

```text
Read blueprint.md. Build scene.html with three.js: our own code.
Text messages float over a dark floor. I steer a lens with arrow keys.
Under the lens, scams turn red and safe messages turn green.
```

**You should see:** a new file, `scene.html`. Double-click it and steer with the arrow keys. **Ours:** about two minutes; one
file of 175 lines; eight messages over a dark grid; the lens turned a scam red and a safe message green.
**If it is blank:** type `The page is blank. Find out why and fix it.`

### 9. Prove it: compare the two (slide 63)

Back in the **first** session, in folder `practice-rea`, which can see both.

```text
Compare mine/scene.html with the code in folio-2019/src.
List every line that matches, and count them.
```

**You should see:** a count. **Ours:** 165 lines compared; 15 matched, all of them lines every web page has (nine page tags such
as `<body>`, six lines that are only `}`); none longer than 20 letters; none of the site's own numbers or effect code.
**Say clearly:** this finds copied lines. It cannot find copied ideas or reworded code, and it is not a legal clearance.

### 10. Write the record (slide 65)

```text
Write mine/docs/decisions/0001-3d-scene.md:
the source, its licence, what we learned,
what is ours, and today's date.
```

**You should see:** one short dated note. **Ours:** `rehearsed-copy/mine/docs/decisions/0001-3d-scene.md`.

## If you get stuck

| You see | Type or do this |
|---|---|
| Setup says `needs_human` | Run it in an ordinary terminal, not inside Claude. If it still says so: `npm install -g rea-agents`, then `rea setup --client claude_code --yes` |
| REA will not install today | Leave out "Use REA to". Claude reads the files itself |
| An answer takes more than 5 minutes | Press `Esc`. Ask a smaller question, or check that you pointed REA at `folio-2019/src` |
| Claude wants to run the website's code | Click **Deny**. Type `Only read the files.` |
| The copy from GitHub fails | On github.com/brunosimon/folio-2019 click the green **Code** button, **Download ZIP**, and unzip it into `practice-rea` |
| Your scene is blank | `The page is blank. Find out why and fix it.` |
| The compare finds real matching lines | `Rewrite those lines in your own way.` Then compare again |
| A student asks "may I do this to site X?" | Walk the three questions on slide 25 with them, aloud |
| Anything else | Raise your hand |

## Open 3D sites that students may study (slide 69), checked on 20 December 2026

| Site | Repository | Licence | Take care |
|---|---|---|---|
| pmndrs racing game | pmndrs/racing-game | MIT | Its README says the art is free too (CC0) |
| Bruno Simon's 2019 portfolio | brunosimon/folio-2019 | MIT | It contains a Tesla Cybertruck model, award trophies and client logos: replace them |
| The three.js examples | mrdoob/three.js | MIT | Each model has its own licence; one is marked non-commercial |
| Codrops: Breaking Glass | codrops/BreakingGlassTransitions | MIT | Small: one effect on an ordinary page |
| Codrops: Cinema Seat Preview | codrops/CinemaSeatPreview | MIT | The film inside is not MIT: credit it |
| Henry Heffernan's 3D desk | henryjeff/portfolio-website | MIT | Code only; the screen inside is a second repository with no licence |

**Look only (no licence, or not published):** brunosimon/my-room-in-3d, enderh3art/Ramen-Shop,
adrianhajdin/project_3D_developer_portfolio, basementstudio/website-2k25, igloo.inc, Lusion, Active Theory. Licences change: have
each team read the licence file itself.

## What we tried, and what we did not (for the instructor)

- **Rehearsed on 20 December 2026** on Windows 10 with Node 26 and REA 7.2.0. A helper Claude (Sonnet) typed the prompts of steps
  3 to 7, 9 and 10 in one session. A second helper, which was allowed to read only the folder `mine`, typed step 8.
- **REA was used through its own command line,** not through the Claude app's tool connection. The analysis is the same; the
  permission questions and the way Claude calls it in the app are not tested.
- **The install (steps 1 and 2) was not done.** The dry run was tried from inside the Claude app and refused (finding 3). We did
  not install REA from a terminal, because that changes your Claude settings and needs your yes. Do steps 1 and 2 yourself once.
- **Our scene was opened in a real Chrome** and steered with the arrow keys: the lens moved, a scam turned red and a safe message
  turned green, with no errors. Nobody has watched it by eye for smoothness.
- **The facts on slides 45, 47 and 50** were checked by opening the files and reading the lines.
- **Not tried:** a Mac; a person typing in the Claude app; the new-session wall in the app (the helpers were two separate
  agents); and REA on a team's own website (slide 68 is a pointer only).
- **About REA's maker:** one developer, known only as "morluto", with no company behind the tool. It is free and its code is
  public (MIT). Get it only from github.com/morluto/rea, rea.tools or the npm package `rea-agents`.
- **The first version of this deck** (18 December) is in `Archive/REA and 3D Websites for Beginners (first version, 18 December)`.
