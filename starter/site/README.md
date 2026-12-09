# The product website (Session 9)

A marketing site (a public web page that explains your product to customers and investors) that costs nothing to
run. The words live in `src/content.ts`; the look comes from the brand kit in `../brand/` (your colours, fonts and
logo, started in Session 2; `..` means "the folder above this one", so `brand/` sits next to `site/` in your
repository).

**What is required, and what is optional.** You start your website in Session 9 and finish it in Session 12. The
required website is **simple and built from your brand kit**. This example also has a 3D scene (`src/Hero3D.tsx`):
a high-end 3D website is an **optional stretch** for teams whose product needs it (Session 12, with the *Build card*
in Lab Briefs). You may keep the 3D scene, change it, or ask Claude Code to remove it.

**Words used on this page**

| Word | Meaning |
|---|---|
| Terminal | The window where you type commands. Windows: **Windows PowerShell**. Mac: **Terminal** |
| Claude Code | The AI assistant that runs inside the terminal after you type `claude`, with a box marked `>` for plain-English requests |
| Node.js, npm | Node.js is a free program that runs JavaScript tools; it is on the setup checklist before the course (if you skipped it, see "Check you have Node.js" in the main `README.md`). npm comes with it and downloads the libraries (ready-made code) the website needs, listed in `package.json` |
| Preview server | A small program on your laptop that shows the website in your browser while you work on it, at an address starting `http://localhost` |
| localhost | Your own laptop, as seen from your browser. Nobody else can see a page at a `localhost` address |
| Build | Turning the website's source code into finished files a web host can serve. They go in `site/dist` |
| Publish (deploy) | Copying the built website to a web host, so anyone with the address can open it |
| GitHub Pages | GitHub's free web hosting. Free for your team's repository, because it is public |
| Cloudflare Pages | Cloudflare's free web hosting, an alternative to GitHub Pages |
| GitHub Actions | GitHub's free service that runs jobs on GitHub's computers. Here, the job in `.github/workflows/site.yml` builds and publishes your site |
| Pull request | A request, on GitHub, to add your branch's changes into `main`, which your teammate approves |

## See the website on your laptop (the preview)

**Why:** you check every change in your own browser before anyone else sees it.

### The easy route: ask Claude Code to run it in the background

"In the background" means the preview keeps running while you carry on talking to Claude Code.

1. Open a terminal. Windows: press the `Windows` key, type `powershell`, click **Windows PowerShell**. Mac: press
   `Cmd+Space`, type `terminal`, press `Enter`.
2. Go into your repository folder (replace `loan-watch` with your own repository's name). Windows:
   ```text
   cd C:\dev\loan-watch
   ```
   Mac:
   ```text
   cd ~/dev/loan-watch
   ```
3. Start Claude Code:
   ```text
   claude
   ```
4. In Claude Code, paste:
   ```text
   Install the website's pieces if needed and start its preview server in the background.
   Tell me the address, and how to stop it. Explain each command first.
   ```
5. Approve each command (**Yes**). The first `npm install` downloads a lot and can take several minutes.
   **You should see** Claude Code give an address, usually `http://localhost:5173`.
6. In the browser, type that address in the address bar and press `Enter`. **You should see** the website, with its
   words first and the 3D scene appearing a moment later.
7. Change things by asking Claude Code (see "Prompts that work well" below). Each saved change appears in the
   browser straight away.
8. When you have finished, in Claude Code:
   ```text
   Stop the website preview you started.
   ```

### The manual route (in the terminal, optional)

Do this in a terminal, not in Claude Code (if Claude Code is open, type `/exit` first), inside your repository folder
(point 2 above). Type one line at a time; the commands are the same on Windows and Mac.

1. Go into the website's folder:
   ```text
   cd site
   ```
2. Download the website's libraries (only needed the first time, or after `package.json` changes):
   ```text
   npm install
   ```
   **You should see** a line such as `added 300 packages` (the number varies).
3. Start the preview server:
   ```text
   npm run dev
   ```
   **You should see** a line containing `http://localhost:5173/`. Open that address in the browser. This terminal is
   now busy: leave it open while you work. Press `Ctrl+C` in it to stop (on a Mac too, it is `Ctrl`).
4. Optional checks, after stopping the preview with `Ctrl+C`. Run the website's tests (they check the page's words
   and the fallbacks used when 3D cannot be shown):
   ```text
   npm test
   ```
   **You should see** a summary with `passed` and no `failed`.
5. Optional: build the finished site, as the web host will:
   ```text
   npm run build
   ```
   **You should see** a line ending in `built in` and a time. The finished site is now in `site/dist`.

## What it is built with (all free)
| Piece | What it does | Licence (the terms for using it) |
|---|---|---|
| React + Vite + Tailwind CSS | The page and its layout (React builds the page from parts, Vite runs the preview and the build, Tailwind styles it) | MIT (free, even for business use) |
| three.js, React Three Fiber, drei | The 3D scene, written in code (no model files to license) | MIT |
| Motion | Elements fading and sliding in as you scroll | MIT |
| Lenis | Smooth scrolling | MIT |
| Fontsource (Inter, Space Grotesk) | Fonts served from your own site, not Google's | SIL Open Font License (free) |

Optional, for later: GSAP (free for commercial use under its "no charge" licence) for animation tied to scrolling;
Spline for designing 3D scenes visually (check its free plan's export terms); Poly Haven (CC0, meaning free for any
use) for free 3D models and lighting; Blender (a free 3D modelling program) with blender-mcp (a connector that lets
Claude control Blender) to have Claude build a custom 3D model, saved in the glTF 3D file format.

## Prompts that work well with Claude Code
Type these in Claude Code, inside your repository folder. Words in angle brackets are yours to replace; a filled-in
example follows where needed.
- `Rewrite site/src/content.ts for our product, following brand/BRAND.md. Every claim must be true and checkable.`
- `Change the 3D scene in site/src/Hero3D.tsx to show <your idea>, built from simple shapes, slowly animated.`
  Filled in: `Change the 3D scene in site/src/Hero3D.tsx to show a stack of glowing coins that rises and falls, built from simple shapes, slowly animated.`
- `Add a section showing three screenshots of our app, with captions.` First put the three picture files in
  `site/public/` (in the file explorer: open your repository folder, then `site`, then `public`, and drag them in).
- `Check the site on a phone-sized screen and with reduced motion turned on, and fix anything that breaks.`

## Good manners for a high-end site
- The words appear first; the 3D scene loads after them and is skipped when the browser cannot draw 3D or the
  visitor has asked for less motion. Keep it that way.
- Every number on the site that comes from made-up data is labelled "synthetic".
- Never put a real customer's name, logo or data on the site without written permission.

## Publish it free

Your changes reach `main` through a pull request (from Session 7). Do not push straight to `main`: open a pull
request for your website branch, your teammate approves and merges it, and the site is published from `main`.
In Claude Code, on your branch:
```text
Commit all of this with a clear message, push my branch, and open a pull request into main
with a clear title and a plain-words description. Give me its web address.
```
Your teammate reviews, approves and merges it in the browser (as in the Session 7 Afternoon Guide, Step 7, or
`docs/HABITS.md`, step 6).

Choose **one** of the two hosts below.

### Option A: GitHub Pages (free, because your repository is public)

**Why:** it publishes from your repository with no extra account. Your team's repository is public, so Pages is
free.

The workflow file `.github/workflows/site.yml` (already in your repository) builds and publishes the site every time
a change to `site/` or `brand/` reaches `main`. You turn it on once. The repository's owner does this, in the browser:

1. Go to your repository page on github.com (for example `https://github.com/asha-patel/loan-watch`).
2. Click **Settings** (in the row of tabs under the repository name).
3. In the left-hand list, click **Pages**.
4. Under **Build and deployment**, click the **Source** drop-down and choose **GitHub Actions**. It saves by itself.
5. Click the **Actions** tab (in the row of tabs at the top).
6. In the left-hand list, click **Website**.
7. Click **Run workflow** (on the right), check the branch says `main`, then click the green **Run workflow** button.
8. Wait two or three minutes, until the run shows a green tick. Refresh the page if needed.
9. Click the run, then the address shown under **deploy**. It looks like `https://asha-patel.github.io/loan-watch/`
   (your username, `.github.io/`, then your repository name). **You should see** your website, live, for anyone with
   the address.

From now on, every merged pull request that changes the website publishes it again automatically.

### Option B: Cloudflare Pages (free, unlimited visits)

**Why:** an alternative free host, if your team prefers Cloudflare or GitHub Pages does not work for you.

**Create a free Cloudflare account** (once, in the browser):
1. Go to `https://dash.cloudflare.com/sign-up`.
2. Type your email address and choose a new password for Cloudflare (type it yourself; never share it in a chat).
   Click **Sign up**.
3. Open your email, find the message from Cloudflare and click the link in it to verify your address.
4. If Cloudflare asks what you want to do or offers a paid plan, choose the **Free** option or skip it. You do not
   need to add a website domain.

**Connect your repository and publish:**
5. In the Cloudflare dashboard (`https://dash.cloudflare.com`), click **Workers & Pages** in the left-hand list
   (it may be under **Compute**).
6. Click **Create** (or **Create application**).
7. Click the **Pages** tab. (If you see a line such as "Looking to deploy Pages?", click **Get started** next to it.)
8. Next to **Import an existing Git repository**, click **Get started**.
9. Click **Connect GitHub**. A GitHub page opens asking you to install the Cloudflare app on your account.
10. Choose **Only select repositories**, pick your team's repository, and click **Install & Authorize** (this lets
    Cloudflare read that one repository; it cannot see your others). Type your GitHub password if asked.
11. Back in Cloudflare, click your repository's name, then **Begin setup**.
12. Fill in the settings exactly:
    - **Project name:** a short name in small letters with hyphens, for example `loan-watch`. It becomes your
      address.
    - **Production branch:** `main`
    - **Framework preset:** `None`
    - **Build command:**
      ```text
      cd site && npm ci && npm run build
      ```
    - **Build output directory:**
      ```text
      site/dist
      ```
    - Open **Environment variables (advanced)**, click **Add variable**, and type the name `NODE_VERSION` and the
      value `26` (the same Node.js version the GitHub workflow uses).
13. Click **Save and Deploy**.
14. Wait two to five minutes. **You should see** "Success! Your project is deployed" and an address such as
    `https://loan-watch.pages.dev`. Click it: **you should see** your website, live.

From now on, every merged pull request into `main` publishes the site again automatically.

### Optional extras
- A custom domain (your own web address, about ₹700–1,000 a year for a `.in` name) is optional; both hosts connect
  one for free.
- Free, privacy-friendly visitor counts (no cookies, the small tracking files websites store): Cloudflare Web
  Analytics.

## On track if…
- [ ] The preview opens at `http://localhost:5173` and shows your product's words and colours.
- [ ] Every claim on the page is true, and synthetic numbers are labelled.
- [ ] Your website changes reached `main` through an approved pull request.
- [ ] Your site opens at its public address (`...github.io/...` or `....pages.dev`).

## If you get stuck

| What you see | Try this |
|---|---|
| `npm` "not recognized" or "command not found" | Node.js is not installed, or the terminal was opened before it was. Install it as in "Check you have Node.js" in the main `README.md`, then open a new terminal |
| `npm install` fails or takes over 15 minutes | Check your internet. Make sure your repository is in `C:\dev` (long Windows paths break it). Ask Claude Code: `Explain why npm install failed and tell me the fix before changing anything.` |
| The browser says "This site can't be reached" at `localhost` | The preview is not running. Ask Claude Code: `Is the website preview running? Start it in the background and give me the address.` |
| The page is blank | Ask Claude Code: `The website preview is blank. Check the build and the browser's errors, and fix it.` |
| Pages says it needs GitHub Pro, or the **Website** run fails at "deploy" | Your repository has been set to private, but team repositories in this course are public. Check it holds no key or real data, then make it public (Settings, General, Danger Zone, Change visibility) |
| There is no **Website** workflow under **Actions** | `.github/workflows/site.yml` is missing from `main`. Ask Claude Code: `Is .github/workflows/site.yml on main? If not, tell me why.` |
| The GitHub Pages site shows but has no styles or pictures | Ask Claude Code: `Our GitHub Pages site loads without styles. Check the SITE_BASE setting in site/vite.config.ts and the workflow.` |
| The Cloudflare build fails | Click the failed deployment and read the log. Check the build command, the output directory `site/dist` and `NODE_VERSION` match step 12 exactly. In Cloudflare: **Settings**, **Build**, edit, then **Retry deployment** |
| Cloudflare does not list your repository | In GitHub: your picture (top right), **Settings**, **Applications**, **Cloudflare Workers and Pages**, **Configure**, and add the repository |
| Still stuck after about 20 minutes | Come to the instructor's office with your laptop and what you tried |
