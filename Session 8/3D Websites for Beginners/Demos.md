# Make your fintech website say wow: the live demo

**Left projector: the slides** (`Slides.pptx`, built from `slides.py`). **Right projector: the Claude app, Code tab, with
Chrome beside it.**

**The demo in one line:** ten steps turn an empty folder into a cinematic landing page for CreditLens, a made-up fintech,
in the style of motionsites.ai. Google Flow makes a photo-real picture and an 8-second film; Claude cuts the film into
frames and builds a page where scrolling plays the film. Two design checkers then review it, and disagree. A tenth step makes it an app that installs on a phone, and the
slides after it show what Google Play would take.

**Time:** 90 minutes for the deck, about 45 of them live, with 8 minutes for questions at the end.

**Cost to students: nothing beyond their Claude Pro plan.**
- **Google Flow** (`labs.google/flow`): 50 free credits a day for every Google account, enough for about five short films.
- **ffmpeg**, through the free Python package `imageio-ffmpeg`.
- **Fonts** from Google Fonts, free under the Open Font Licence.
- **The installable app** (Try it 10): free. Only a Google Play listing costs money: Google's one-time US$25 fee,
  optional, and not paid by the course.

## Four things about Google Flow (from Google's own help pages)

| | What it means for class |
|---|---|
| **Visible watermark in India** | Every Flow picture and film made in India carries a visible AI mark. Students must never remove it. The page says the film was made with AI |
| **Busy hours** | Free video can be blocked from 2 to 5 AM UTC, which is **7:30 to 10:30 AM in India**. Make the class film the evening before |
| **18 and over** | Flow needs an adult Google account. A student under 18 uses a teammate's film, or the live-3D pages |
| **50 credits a day** | No rollover. Write the prompt carefully, then generate |

Google says it does not claim ownership of what you generate. Its terms and its list of banned uses still apply.

## What was rehearsed, and how (December 2026, Windows, Chrome)

| Part | What was really done |
|---|---|
| The pages | Written as Claude would answer each prompt, kept in `rehearsed-copy/cinematic/`: `1-flat`, `4-editorial`, `6-scroll-film`, `7-fast-and-kind`, `8-checked`, `9-final`, `10-app` (with `manifest.webmanifest`, `sw.js`, `icons/`) |
| The frames | Cut with the exact `imageio-ffmpeg` command from Try it 5 |
| Do they work? | Opened in Chrome, scrolled and screenshotted by a script, on desktop and phone sizes |
| Is the app installable? | `10-app.html` served from localhost: Chrome's own install check reported no errors, and the service worker registered. The Install click itself was not rehearsed |
| Google Play facts | Checked on Google's Play Console help pages in December 2026: US$25 once, ID check, 12 testers for 14 days, the financial features form |
| The picture and film | Made by the instructor in Google Flow with the prompts in Try its 2 and 3 |

**Not tested:** the prompts typed into the Claude app itself, its permission questions, the `/hallmark` and
`/impeccable` commands inside Claude Code, installing on a real phone, PWABuilder, and anything on a Mac. Every run gives a different page and a different film.
**Do all ten steps once yourself before class.**

---

## Before class (the evening before, 30 minutes)

1. Make a folder `C:\dev\wow-site` (Mac: `dev/wow-site` in your home folder).
2. **Make the picture and the film** (Try its 2 and 3) in Google Flow, after 10:30 AM India time. Save them in `wow-site` as
   `hero.jpg` and `hero.mp4`. Keep a copy elsewhere: they are the class's back-up.
3. **Only for Try it 8: install Hallmark.** In the Claude app, Code tab, in any folder:
   ```text
   Run: npx skills add nutlope/hallmark -g --agent claude-code
   Then tell me in plain words what it installed and where.
   ```
   It needs Node.js 18 or newer. **Do not set `TOGETHER_API_KEY`:** without that key Hallmark sends nothing anywhere.
4. **Only for the class vote (optional): install Impeccable**, so that `/impeccable critique` and `/impeccable bolder` work:
   ```text
   Run: npx impeccable install --providers=claude
   Then run: npx impeccable telemetry off
   Then tell me in plain words what was installed, and show me any hook it added.
   ```
   A hook is a check that runs by itself after Claude edits a file. Read what it added.
5. Run Try its 1, 4 to 10 once in `wow-site`. Then delete everything except `hero.jpg` and `hero.mp4`, so class starts
   with those two files.
6. **The back-up:** if a live run fails, open the matching page from `rehearsed-copy/cinematic/` in Chrome, or show the
   before-and-after slide.

## Timeline

| Minute | Part | Slides |
|---|---|---|
| 0 | Where we are going, what you will have | 1 to 3 |
| 3 | How the best sites do it (open one on motionsites.ai), quick check | 4 to 8 |
| 9 | Free tools, Flow's four rules | 9 to 11 |
| 13 | Try its 1 to 4: flat page, picture, film, premium layout | 12 to 21 |
| 28 | Try its 5 to 7: frames, scroll film, phones | 22 to 27 |
| 41 | Try its 8 and 9, class vote (instructor) | 28 to 32 |
| 49 | Going further: live 3D on top (open `rehearsed-copy/3d-layer/5-art-direction.html`, then `6-physics.html`) | 33 |
| 53 | From website to phone app: Try it 10, Google Play, quick check | 34 to 43 |
| 65 | Legal and safety, two quick checks | 44 to 53 |
| 77 | On track, stuck table, this afternoon | 54 to 57 |
| 82 | Questions | |

**Running late?** Show Try its 2 and 3 from the files you made (do not generate live), skip Try its 8 and 9 (show their
before-and-after slides). Never skip Try it 10's Google Play slides: teams will ask.

---

## Try it 1: A plain landing page (1 min · slide 14)

In the Claude app, Code tab, folder `wow-site`.
```text
Make a new file index.html: a one-page website for CreditLens, a made-up fintech that warns lenders about risky small-business loans months earlier. Dark background #0b1220, amber #e8a33d buttons, green #2bb673 for good news. A logo, a headline, one sentence, a "Book a demo" button and three short benefits. Plain HTML and CSS. Then open it in my browser.
```
- Claude asks to create `index.html`: **Yes**. It may ask to run a command that opens Chrome: **Yes**.
- **You should see** a dark page with amber buttons. Rehearsed: `1-flat.html`.

## Try it 2: The hero picture, in Google Flow (instructor, 3 min · slide 16)

In the browser, `labs.google/flow`, signed in. Start a new project, choose to create an image, paste:
```text
Photorealistic studio photograph, wide 16:9: a polished brass magnifying glass floating in mid-air above a neat stack of paper ledgers and invoices on a dark stone plinth. Deep navy background, one warm amber light from the upper right, soft fog, shallow depth of field, cinematic, high detail. Empty dark space on the left third for a headline. No text, no numbers, no logos, no people, no banknotes, no famous buildings or landmarks.
```
- **You should see** a few pictures. Pick the one with the clearest empty space on the left. Note the small AI watermark.
- Download it and save it in `wow-site` as `hero.jpg`. Before 10:30 AM, **show the one you made the evening before.**
- Point out the last sentence of the prompt: "no logos, no people, no banknotes, no famous buildings or landmarks". That
  is the legal part of the prompt.

## Try it 3: Turn the picture into a film (instructor, 3 min · slide 18)

In Flow, make a video with `hero.jpg` as the first frame (the option to start from a picture), 8 seconds, no sound:
```text
Slow, smooth camera push-in towards the magnifying glass. The glass turns slightly and catches the warm light; the top invoice beneath it comes into sharp focus. Fine dust drifts through the light beam. Calm, premium, cinematic. No text, no people, no camera shake.
```
- It takes 2 to 4 minutes; talk through slide 19 meanwhile. Download it, save it in `wow-site` as `hero.mp4`.
- If Flow says video is not available now: busy hours. Use the film from the evening before.

## Try it 4: A premium layout (2 min · slide 20)

Back in the Claude app, folder `wow-site`:
```text
Redesign index.html as a premium launch page around hero.jpg: the picture fills the whole screen, darker on the left so the text reads. A giant word "SEE" in Inter Tight extra bold, with "sooner." in Instrument Serif italic, amber, just below it. A thin menu, a small glass card on the right with a made-up case (borrower, months tracked, warning signs, status), a big "01", a "Book a demo" button and "Scroll to look closer". Open it again.
```
- **You should see** the picture full-screen with huge type over its dark side. Rehearsed: `4-editorial.html`.
- If the text is hard to read: `Darken the left side of the picture more.`

## Try it 5: Cut the film into frames (1 min · slide 22)

```text
Install the Python package imageio-ffmpeg, then use its ffmpeg to cut hero.mp4 into WebP pictures: 24 a second, at the film's own size, in frames/desktop; and 12 a second, 480 pixels wide, in frames/phone. Tell me how many pictures each folder has, and how big each folder is.
```
- Claude asks to install a package (`pip install imageio-ffmpeg`): **Yes**. It is free and stays on this laptop.
- **You should see** two new folders: 192 and 96 pictures, about 9 MB and 1.6 MB in rehearsal. Open `frames/desktop` in File Explorer to show them.

## Try it 6: Scroll plays the film (3 min · slide 24)

```text
Make the hero a film that scrolling plays: make it four screens tall, keep it fixed on screen while it scrolls, and draw the frames from frames/desktop on a canvas, so scrolling down plays forward and up plays back. Show three lines in turn: "Sales fell for three months.", "Borrowing rose at the same time.", "CreditLens flagged it in week one." Then a cream section "Built for a credit committee" with three numbered rows. Open it again.
```
- Scroll slowly on the right screen, then back up. **You should see** the film move only as you scroll, and the three
  lines appear in turn. Rehearsed: `6-scroll-film.html`.
- If nothing moves: `The film does not play when I scroll. Check the frame file names and fix it.`

## Try it 7: Fast and kind (2 min · slide 26)

```text
Make the film fast and kind. On phones (narrower than 700 px) use frames/phone, a short menu and no case card. Show hero.jpg until the first frames arrive, and load the frames only after the page has appeared. For visitors who ask for reduced motion, show hero.jpg and no film. Then list what you changed in plain words.
```
- To see the phone version, in Chrome: right-click the page, **Inspect**, click the phone-and-tablet icon at the top left
  of the panel, choose a phone (for example **iPhone 12 Pro**) and press `Ctrl+R` (Mac `Cmd+R`). Close the panel with its
  **X** afterwards. Rehearsed: `7-fast-and-kind.html`.

## Try it 8: Hallmark's check (instructor only, 3 min · slide 28)

```text
/hallmark audit ./index.html
```
Then:
```text
Fix every FAIL that Hallmark found, except the italic accent word, which is our art direction on purpose. Then run the audit again and show me the last line.
```
- **You should see** problems grouped as FAIL (must fix), REFLEX (taste) and WARN. In rehearsal: 8 FAIL before, 0 after. Rehearsed: `8-checked.html`.

## Try it 9: A second opinion from Impeccable (instructor only, 1 min · slide 30)

```text
Run: npx impeccable detect index.html
Then tell me in plain words which findings are about our art direction, and which are real problems.
```
- **You should see** 4 findings in rehearsal: one real problem (amber text on cream, contrast 3.9 to 1, below the 4.5
  needed) and three about taste (the italic serif headline, Instrument Serif). Fix the real one: `Make the amber text on
  the cream section darker, so it reaches 4.5 to 1.`
- **Say:** "Hallmark passed this page. Impeccable found one real problem it missed, and calls the rest AI-made. Both can be right: the motionsites look is
  premium today, and that is why it is becoming a cliché." Then the class vote (slide 32).
- If time and Impeccable is installed: `/impeccable critique the hero`, then `/impeccable bolder the hero`. Not rehearsed.

## Try it 10: Make it a phone app (2 min · slide 36)

In the Claude app, Code tab, folder `wow-site`. Say first: "An app that installs from the browser is called a progressive
web app. It needs three small things: a manifest (its name, icon and colours), icons, and a service worker (a small script
that lets it open without internet)."
```text
Make this site installable as an app. Add a web app manifest (name CreditLens, start page index.html, its own window without the browser bar, colours #0b1220), app icons of 192 and 512 pixels (an amber magnifying glass on navy), and a small service worker that saves the page and hero.jpg for use offline. Then serve this folder on localhost and open it in Chrome.
```
- **Claude will ask** to create the files, perhaps to install Pillow (a free Python picture library) for the icons, and to
  start a small web server. Answer Yes to each. The server only serves this folder, only to this laptop.
- **You should see** Chrome open `http://localhost:` followed by a number, and a small install icon (a screen with an
  arrow) at the right of the address bar. Click it, then **Install**. CreditLens opens in its own window, with no address
  bar, and its icon appears in the Start menu (Mac: Applications, in Finder). Rehearsed: `10-app.html`.
- **Point at:** the four new files in the folder, and the app window beside the browser tab: the same page, now an app.
- **If there is no install icon:** the page was opened as a file. In Claude: `Why can't Chrome install this page? Fix it.`
  Fallback: slide 37.
- **Reset:** in the app window, the three dots at the top right, **Uninstall CreditLens**, then delete the four files.
- **Then slides 38 to 43:** putting it on a phone (GitHub Pages), what Google Play takes, and the quick check. Say clearly:
  the web app is free; Google Play costs US$25 once, needs an adult with ID, and 12 testers for 14 days, so a class demo
  stays in closed testing.

---

## Safety and legal points to say out loud (slides 41 and 44 to 53)

- AI pictures and films: keep the watermark, say the film is AI-made, no real people, brands, logos or banknotes, and
  never upload a customer's document to make a picture.
- Every library and font used is free for business: MIT, Apache 2.0, the Open Font Licence. Keep their notices.
- Never copy another company's site or a motionsites.ai template: take the ideas, not the layout, words or pictures.
- On a finance website: no promised returns, no "guaranteed", no regulator or bank logos, label made-up numbers, and ask
  consent on every form.
- For launch, host the fonts yourself, so visitors' details do not go to Google.
- A store listing makes the app public: a made-up demo stays in closed testing, the privacy policy and Data safety
  form must be true, and the developer's name and email are shown on the store page.
- Never install an app file sent on WhatsApp, and never ask customers to: that is how fake loan apps spread.

## If you get stuck

| What you see | What to do |
|---|---|
| Flow says video is not available now | Busy hours (7:30 to 10:30 AM India time). Use the film you made the evening before |
| Flow says there are no credits left | Today's 50 are used. Use the back-up film, or a teammate's account |
| Claude cannot open the browser | Double-click `index.html` in File Explorer (Mac: Finder) |
| The picture shows, but scrolling does nothing | In Claude: `The film does not play when I scroll. Check the frame file names and fix it.` |
| `pip` is not recognised | Python is missing: the Setup card installs it. Meanwhile, show slide 23 |
| `/hallmark` or `/impeccable` is not recognised | Not installed: do "Before class", step 3 or 4. Try it 9 (`npx impeccable detect`) works without it |
| No install icon in Chrome | The page was opened as a file, not from localhost. In Claude: `Why can't Chrome install this page? Fix it.` |
| A run takes longer than 5 minutes | Show the before-and-after slide and move on; let it finish in the background |
| Anything else | Show the before-and-after slide for that step and move on |
