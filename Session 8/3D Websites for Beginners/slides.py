"""Make your fintech website say wow: a cinematic landing page, the kind on motionsites.ai, built live with Claude Code
and free tools. A stand-alone 90-minute deck, any session (the topic is Session 9's).
Build with: python tools/slides/build_deck.py "Course Materials/3D Websites for Beginners"

The look of the best sites comes from a photo-real AI film that plays as you scroll (a "scroll-scrubbed" film). Students
make the picture and the film with Google Flow (free daily credits), cut the film into frames with ffmpeg through a free
Python package, and have Claude build the page. Nothing costs money beyond the Claude Pro plan. Try it 10 makes the page an installable app (free); the slides after it
show the optional route to Google Play, which costs Google's one-time US$25 fee (checked December 2026).

Every file is made in class from the prompts on the slides. Rehearsal: December 2026, Windows, Chrome. The pages are in
rehearsed-copy/cinematic/; the older live-3D pages (three.js, Rapier) are in rehearsed-copy/3d-layer/. Demos.md says what
was and was not tested.
"""
SESSION = None                      # not tied to one session: the footer shows only the title
TITLE = "Make your fintech website say wow"

SITE = "In the Claude app, Code tab, folder wow-site (type it with me)"
FLOW = "In the browser: labs.google/flow (instructor now; students this afternoon)"


def try_it(n, title, prompt, watch, expect, notes, where=SITE, **k):
    return {"kind": "demo", "chip": f"Try it  ·  {n}", "title": title, "where": where, "type": prompt,
            "watch": watch, "expect": expect, "notes": f"Try it {n} in Demos.md. {notes}", **k}


def ba(n, title, change, so_what, before=None, after=None, before_img=None, after_img=None, **k):
    d = {"kind": "before_after", "title": title, "change": change, "so_what": so_what,
         "before": before or [], "after": after or [], "notes": f"Before and after for Try it {n}. Also the fallback if the live run fails.", **k}
    if before_img:
        d["before_img"] = before_img
    if after_img:
        d["after_img"] = after_img
    return d


WATERMARK = {"title": "Flow put a small watermark on your hero film. Can you crop it out?",
             "options": ["Yes: it is your film", "Yes, if nobody can see where it was",
                         "No: leave it, and say the film was made with AI", "Only on the phone version"]}
PLAY = {"title": "Your team wants CreditLens on Google Play by Friday. What is realistic?",
        "options": ["Public on Google Play by Friday", "Installable from your website today; on Google Play in three weeks at the earliest",
                    "Ask Claude to pay the fee and publish it", "Skip the store: send the app file to customers on WhatsApp"]}
COIN = {"title": "You found a beautiful 3D coin on another fintech's website. Can you use it?",
        "options": ["Yes: it is on the public internet", "Yes, if you change its colour",
                    "No: make your own, or use a CC0 or bought model", "Yes, if you credit them in small print"]}
RATE = {"title": "Your hero film makes the loan rate hard to read. What do you do?",
        "options": ["Keep it: it looks amazing", "Darken the film behind the text, or move the text",
                    "Put the rate inside the film", "Remove all the text"]}

SLIDES = [
    {"kind": "title", "title": "Make your fintech website say wow",
     "subtitle": "A cinematic landing page, built live with Claude Code\nand free AI tools, in ten steps",
     "notes": "90 minutes, with time for questions at the end. Left screen: these slides. Right screen: the Claude app, Code tab, and Chrome beside it. Nothing to buy: "
              "Claude Pro (from the university), Google Flow's free daily credits, and free open-source tools. Make the class picture "
              "and film in Google Flow the evening before (Demos.md): Flow can block free video in India between 7:30 and 10:30 AM."},

    ba(0, "Where we are going in the next 90 minutes", "the same page, after ten steps",
       "a site a bank remembers, made with tools that cost nothing",
       before_img="demo-shots/1-after.png", after_img="demo-shots/final-desktop.png",
       before_head="Minute 13", after_head="Minute 60", thread=""),

    {"kind": "compare", "title": "What you will have by the end", "thread": "",
     "left": ("Understand", ["How the best sites turn a film into a scroll", "What makes a page look premium",
                             "What is free, and what is legal for a startup"], "plain"),
     "right_col": ("Make", ["A photo-real hero picture and film, made with AI", "A page where scrolling plays the film",
                            "A version that is fast on phones and kind to everyone",
                            "An app icon on your phone: free today, Google Play if you choose"], "good"),
     "caption": "CreditLens, its borrower and every number in it are made up.",
     "notes": "CreditLens is a made-up product: it warns lenders about risky small-business loans. Use your own team's product "
              "in the afternoon."},

    # How the best sites do it --------------------------------------------------------------------------------------
    {"kind": "section", "thread": "Concept", "title": "How the best sites do it", "minutes": 6,
     "subtitle": "A flipbook, played by your scroll"},
    {"kind": "steps", "title": "The secret: a flipbook that your scroll turns", "thread": "Concept",
     "steps": [("One picture", "A photo-real still, made with AI"),
               ("A short film", "The AI moves the camera: 8 seconds"),
               ("Many frames", "The film cut into about 200 pictures"),
               ("Scroll turns the pages", "Scroll down: forward. Up: backward")],
     "caption": "This is how Apple's product pages work, and the motionsites.ai pages too.",
     "notes": "Open motionsites.ai on the right screen and scroll one example, such as Deepfrost (a cabin in the snow): look, "
              "never copy. Point out: one picture, huge type, a small info card, and a film that moves only when you scroll."},
    {"kind": "cards", "title": "What makes it look premium", "thread": "Concept",
     "cards": [("One subject", "One photo-real object, lit like a studio shot. Nothing else in the frame"),
               ("Huge type", "One giant word, and an italic serif word beside it"),
               ("Quiet details", "A small glass card, a big '01', a thin menu, a scroll hint"),
               ("A story", "Each part of the scroll says one thing, in order")],
     "notes": "The italic serif accent is fashionable right now. Later, two design checkers will argue about it."},
    {"kind": "mcq", **RATE},
    {"kind": "mcq", **RATE, "reveal": True, "answer": 1,
     "why": "In finance, the facts come first. Text inside a film cannot be read by screen readers or found by Google."},

    # Free tools and the rules -----------------------------------------------------------------------------------------
    {"kind": "section", "thread": "Tools", "title": "Free tools, and the rules that come with them", "minutes": 4,
     "subtitle": "Nothing to buy beyond your Claude Pro plan"},
    {"kind": "table", "title": "Today's tools, all free", "thread": "Tools",
     "header": ["Tool", "Job", "Made by", "Cost"], "widths": [2.6, 3.8, 3.4, 2.8], "row_h": 0.5, "size": 15,
     "rows": [["Claude Code", "Builds the whole page", "Anthropic, USA", "Your Claude Pro plan"],
              ["Google Flow", "Makes the picture and the film", "Google, USA", "Free: 50 credits a day"],
              ["ffmpeg (via imageio-ffmpeg)", "Cuts the film into frames", "Open source (free)", "Free"],
              ["Instrument Serif, Inter Tight", "The fonts", "Open-source fonts (OFL)", "Free"],
              ["Hallmark, Impeccable", "Check the design", "Together AI; Paul Bakaus (USA)", "Free (instructor today)"]],
     "notes": "Google Flow is at labs.google/flow. Each account gets 50 free credits a day, enough for about five short films; unused "
              "credits do not carry over. ffmpeg is the free tool almost every video website uses; the Python package imageio-ffmpeg "
              "brings it without a separate install."},
    {"kind": "cards", "title": "Four things to know about Google Flow", "thread": "Tools",
     "cards": [("The watermark stays", "In India, Flow marks every picture and film as AI-made. Never remove it"),
               ("Busy hours", "Free video can be blocked 7:30 to 10:30 AM India time. Make films later in the day"),
               ("18 and over", "Flow needs an adult Google account. Under 18? Use your teammate's, or the live-3D version"),
               ("5 films a day", "50 free credits a day. Write your prompt carefully, then press Generate")],
     "notes": "These come from Google's own Flow help pages. The watermark is also honest labelling: India's rules increasingly "
              "expect AI-made media to be marked. The page we build says the film was made with AI."},

    # Build it live -------------------------------------------------------------------------------------------------------
    {"kind": "section", "thread": "Claude Code", "title": "Build it live", "minutes": 40,
     "subtitle": "Nine steps, one page. Each takes one to four minutes"},
    {"kind": "steps", "title": "Get ready: one empty folder", "thread": "Claude Code",
     "steps": [("Make the folder", "Windows: C:\\dev\\wow-site\nMac: dev/wow-site in your home folder"),
               ("Open it", "Claude app, Code tab, choose the folder wow-site"),
               ("Keep Chrome open", "Pages open there. Put it beside Claude")],
     "notes": "Make the folder in File Explorer (Windows) or Finder (Mac): right-click, New, Folder. When Claude asks to create or "
              "change a file in this folder, read the request and choose Yes. Delete the folder to undo everything."},

    try_it(1, "A plain landing page first",
           "Make a new file index.html: a one-page website for CreditLens, a made-up fintech that warns lenders about risky "
           "small-business loans months earlier. Dark background #0b1220, amber #e8a33d buttons, green #2bb673 for good news. "
           "A logo, a headline, one sentence, a \"Book a demo\" button and three short benefits. Plain HTML and CSS. "
           "Then open it in my browser.",
           ["Claude asks to create index.html: Yes", "Chrome opens the page"],
           ["A dark page, amber buttons", "Clean, and forgettable"],
           "The 'before' for the whole session. About 1 minute."),
    ba(1, "A page that works, and nobody remembers", "an empty folder became a working page",
       "this is where most AI-made sites stop. We keep going",
       before=["wow-site/", "", "(empty)"], after_img="demo-shots/1-after.png"),

    try_it(2, "The hero picture, in Google Flow",
           "Photorealistic studio photograph, wide 16:9: a polished brass magnifying glass floating in mid-air above a neat "
           "stack of paper ledgers and invoices on a dark stone plinth. Deep navy background, one warm amber light from the "
           "upper right, soft fog, shallow depth of field, cinematic, high detail. Empty dark space on the left third for a "
           "headline. No text, no numbers, no logos, no people, no banknotes, no famous buildings or landmarks.",
           ["Flow makes several pictures: pick the best", "The empty left third: room for the headline"],
           ["A studio-quality still", "A small AI watermark in a corner"],
           "Instructor: show the picture you made the evening before, then press Generate live only if it is after 10:30 AM. "
           "Download it, save it in wow-site as hero.jpg.", where=FLOW),
    ba(2, "One sentence became a studio photograph", "a prompt became a photo-real picture",
       "a product shot that would cost a studio day, for free. You own it; Google does not claim it",
       before=["Google Flow", "", "(an empty prompt box)"], after_img="demo-shots/2-after.png"),

    try_it(3, "Turn the picture into a film",
           "Slow, smooth camera push-in towards the magnifying glass. The glass turns slightly and catches the warm light; the "
           "top invoice beneath it comes into sharp focus. Fine dust drifts through the light beam. Calm, premium, cinematic. "
           "No text, no people, no camera shake.",
           ["In Flow: use hero.jpg as the first frame", "8 seconds, no sound"],
           ["The camera glides in", "The picture comes alive"],
           "About 2 to 4 minutes to generate. Download it, save it in wow-site as hero.mp4.", where=FLOW),
    ba(3, "A still became a film", "the camera now moves through the scene",
       "this movement is what the scroll will play",
       before_img="demo-shots/2-after.png", after_img="demo-shots/3-after.png", before_head="hero.jpg", after_head="hero.mp4, frame by frame"),

    try_it(4, "A premium layout around the picture",
           "Redesign index.html as a premium launch page around hero.jpg: the picture fills the whole screen, darker on the left "
           "so the text reads. A giant word \"SEE\" in Inter Tight extra bold, with \"sooner.\" in Instrument Serif italic, amber, "
           "just below it. A thin menu, a small glass card on the right with a made-up case (borrower, months tracked, warning "
           "signs, status), a big \"01\", a \"Book a demo\" button and \"Scroll to look closer\". Open it again.",
           ["Giant word, italic word, small card", "Fonts from Google Fonts, free"],
           ["A motionsites-style hero", "Same words, a different league"],
           "About 2 minutes. If the text is hard to read: Darken the left side of the picture more."),
    ba(4, "Same message, a different league", "a full-screen picture, huge type, quiet details",
       "people judge a financial product by its website before they read a word",
       before_img="demo-shots/1-after.png", after_img="demo-shots/4-after.png"),

    try_it(5, "Cut the film into frames",
           "Install the Python package imageio-ffmpeg, then use its ffmpeg to cut hero.mp4 into WebP pictures: 24 a second, "
           "at the film's own size, in frames/desktop; and 12 a second, 480 pixels wide, in frames/phone. Tell me how many "
           "pictures each folder has, and how big each folder is.",
           ["Claude asks to install a package: Yes", "Two new folders appear"],
           ["192 desktop frames, 96 phone frames", "About 9 MB and 1.6 MB"],
           "About 1 minute. The package is free and stays on the laptop. Every frame is one page of the flipbook."),
    ba(5, "One film, two flipbooks", "one video file became numbered pictures",
       "phones get smaller, fewer frames, so the page stays fast",
       before=["wow-site/", "  hero.jpg", "  hero.mp4", "  index.html"],
       after=["wow-site/", "  frames/desktop/", "    f_001.webp ... f_192.webp", "  frames/phone/",
              "    f_001.webp ... f_096.webp"]),

    try_it(6, "Scroll plays the film",
           "Make the hero a film that scrolling plays: make it four screens tall, keep it fixed on screen while it scrolls, and "
           "draw the frames from frames/desktop on a canvas, so scrolling down plays forward and up plays back. Show three "
           "lines in turn: \"Sales fell for three months.\", \"Borrowing rose at the same time.\", \"CreditLens flagged it in "
           "week one.\" Then a cream section \"Built for a credit committee\" with three numbered rows. Open it again.",
           ["Scroll slowly, then back up", "The lines appear one by one"],
           ["The film moves only when you scroll", "The story told in three lines"],
           "About 3 minutes. If nothing moves: Check that the frame file names in the code match the folder."),
    ba(6, "Scrolling now tells the story", "scroll position picks the frame",
       "the visitor discovers the warning the way an analyst would",
       before_img="demo-shots/6-before.png", after_img="demo-shots/6-after.png", before_head="Top of page", after_head="Scrolled down"),

    try_it(7, "Fast on phones, kind to everyone",
           "Make the film fast and kind. On phones (narrower than 700 px) use frames/phone, a short menu and no case card. "
           "Show hero.jpg until the first frames arrive, and load the frames only after the page has appeared. For visitors "
           "who ask for reduced motion, show hero.jpg and no film. Then list what you changed in plain words.",
           ["Chrome: right-click, Inspect, the phone icon", "Choose a phone size, reload"],
           ["A clean phone layout", "A plain list of the changes"],
           "About 2 minutes. Reduced motion is a setting some people turn on because motion makes them dizzy or ill."),
    ba(7, "The same site on a phone", "smaller frames, a short menu, the still first",
       "most of your Indian users are on a phone, many on a cheap one",
       before_img="demo-shots/7-before-framed.png", after_img="demo-shots/7-after-framed.png"),

    try_it(8, "A design check (instructor only)",
           "/hallmark audit ./index.html\n"
           "Fix every FAIL that Hallmark found, except the italic accent word, which is our art direction on purpose. "
           "Then run the audit again and show me the last line.",
           ["FAIL: must fix. REFLEX: a matter of taste", "Most FAILs are about access and phones"],
           ["Before: 8 FAIL", "After: 0 FAIL"],
           "Instructor only: needs Hallmark installed the day before (Demos.md). About 3 minutes.",
           where="In the Claude app, Code tab, folder wow-site (instructor only)"),
    ba(8, "A picky reviewer, before a bank sees it", "every must-fix problem fixed",
       "a checker catches what excitement misses. You still decide on taste",
       before=["sloplint: 8 FAIL, 12 REFLEX, 4 WARN", "", "3 colours outside the palette", "story lines hidden without script",
               "arrows glued to button labels", "italic inside a heading"],
       after=["sloplint: 0 FAIL, 13 REFLEX, 4 WARN", "", "every colour in one palette", "lines visible without script",
              "plain 'Book a demo' labels", "kept: the italic accent words"]),

    try_it(9, "A second opinion (instructor only)",
           "Run: npx impeccable detect index.html\n"
           "Then tell me in plain words which findings are about our art direction, and which are real problems.",
           ["A different reviewer, with different taste", "No install: npx fetches it for this one run"],
           ["Hallmark said 0 must-fix", "Impeccable finds one real problem, and calls the rest AI-made"],
           "Instructor only, about 1 minute. Impeccable is by Paul Bakaus (Google, creator of jQuery UI), Apache 2.0. It downloads "
           "a small checking program once, into a hidden .impeccable folder in your home folder.",
           where="In the Claude app, Code tab, folder wow-site (instructor only)"),
    ba(9, "Two reviewers, two opinions", "a page that passed one checker fails another's taste test",
       "today's premium look is tomorrow's cliché. You decide, and say why",
       before=["Hallmark", "", "0 FAIL", "access, phones, palette: fixed", "", "\"Done?\""],
       after=["Impeccable: 4 findings", "", "[low-contrast] amber on cream,", "  3.9 to 1: a real problem, fix it",
              "[italic-serif-display] the hero", "[overused-font] Instrument Serif", "  both: taste, our call"],
       before_head="Reviewer 1", after_head="Reviewer 2"),
    {"kind": "ask", "title": "Keep the italic serif word, or make the hero bolder?", "kicker": "Class vote",
     "subtitle": "Hands up. Then, if time: /impeccable critique the hero, and /impeccable bolder the hero",
     "notes": "Both checkers call the italic serif accent a sign of AI design. motionsites.ai uses it because it looks premium today; "
              "that is exactly why it is becoming a cliché. No right answer: the team decides, and writes down why."},

    {"kind": "cards", "title": "Going further: add live 3D on top", "thread": "Claude Code",
     "cards": [("Glowing points", "Thousands of points of light drifting over the film (three.js, free)"),
               ("Falling coins", "A button drops gold coins into a jar, with real physics (Rapier, free)"),
               ("In React", "@react-three/fiber and @react-three/rapier do the same inside your team's app")],
     "caption": "Rehearsed pages for each are in the deck's folder: rehearsed-copy/3d-layer.",
     "notes": "About 4 minutes. On the right screen, open rehearsed-copy/3d-layer/5-art-direction.html (the glowing points), then 6-physics.html and press its button: coins fall into the jar. All of it is MIT or Apache licensed: free for a startup."},

    # Phone app ------------------------------------------------------------------------------------------------------------------
    {"kind": "section", "thread": "Phone app", "title": "From website to phone app", "minutes": 12,
     "subtitle": "The same code, with its own icon on the phone"},
    {"kind": "table", "title": "Three ways onto a phone", "thread": "Phone app",
     "header": ["Route", "What it is", "Cost", "Time"], "widths": [2.7, 5.0, 2.5, 1.8], "row_h": 0.62, "size": 15,
     "rows": [["Installable web app", "Your site, installed from the browser, with its own icon and window", "Free", "Minutes"],
              ["Google Play", "The same site, wrapped by PWABuilder (Microsoft, free) into an Android app", "US$25 once (Google's fee)", "3+ weeks"],
              ["Apple App Store", "Not in this course: needs a Mac, and Apple rejects apps that are only a website", "US$99 a year", "Weeks"]],
     "caption": "Today: the first route, live. Google Play: what it takes, so your team can decide.",
     "notes": "An installable web app is also called a progressive web app, or PWA: a website with three small extra files that "
              "let a phone or laptop install it like an app. On Android, Chrome can install it; on iPhone, Safari's Add to Home "
              "Screen does. Apple's App Review Guideline 4.2 (minimum functionality) rejects apps that are just a website in a "
              "frame."},

    try_it(10, "Make it a phone app",
           "Make this site installable as an app. Add a web app manifest (name CreditLens, start page index.html, its own "
           "window without the browser bar, colours #0b1220), app icons of 192 and 512 pixels (an amber magnifying glass on "
           "navy), and a small service worker that saves the page and hero.jpg for use offline. Then serve this folder on "
           "localhost and open it in Chrome.",
           ["Claude asks to create files and start a server: Yes", "An install icon at the right of Chrome's address bar"],
           ["Click it, then Install: CreditLens opens in its own window", "Its icon in the Start menu (Mac: Applications)"],
           "About 2 minutes. A manifest is a small file that gives the app its name, icon and colours; a service worker is a "
           "small script that lets the app open without internet. Installing needs the page served from localhost (a web "
           "server on this laptop): a page opened as a file cannot be installed. To undo: in the app window, three dots, "
           "Uninstall CreditLens."),
    ba(10, "Four small files made the website an app", "a manifest, a service worker and two icons",
       "one set of code is your website and your app. Fix it once, both change",
       before=["Chrome's install check:", "", "no-manifest", "", "(a website in a tab)"],
       after=["wow-site/", "  manifest.webmanifest", "  sw.js", "  icons/icon-192.png, icon-512.png", "",
              "Chrome's install check: no errors", "Install CreditLens: in the address bar"]),
    {"kind": "steps", "title": "Put it on your own phone (this afternoon)", "thread": "Phone app",
     "steps": [("Put it online", "GitHub Pages: free for a public repository. Ask Claude to set it up"),
               ("Open the link", "Chrome on Android, Safari on iPhone"),
               ("Install it", "Android: three dots, Install app\niPhone: Share, Add to Home Screen"),
               ("Tap the icon", "It opens full-screen, like any app")],
     "caption": "A public repository can be read by anyone: never put a key, a password or real data in it.",
     "notes": "GitHub Pages is GitHub's free website hosting. Prompt for Claude: Publish this folder with GitHub Pages from my "
              "public repository, and tell me the web address. The address starts with https, which phones need before they "
              "will install an app. Saving the folder to GitHub is taught in the Git session; repeat it in full for teams "
              "that have not done it yet."},
    {"kind": "cards", "title": "Can it go on Google Play? Yes, with four conditions", "thread": "Phone app",
     "cards": [("US$25, once", "Google's one-time fee, by a card in your own name. The course does not pay it"),
               ("A verified adult", "Google checks a government ID in your legal name. Under 18: an adult teammate owns it"),
               ("12 testers, 14 days", "New personal accounts must run a closed test with 12 or more testers for 14 days"),
               ("A finance form", "Every app declares its money features. Lending apps in India must be on RBI's list")],
     "notes": "Checked on Google's Play Console help pages, December 2026. The fee is non-refundable, and Google does not take "
              "prepaid cards. The 12-tester rule applies to personal accounts made after 13 November 2023; the testers must stay "
              "opted in for the 14 days before you apply for production (public) access. Google's Financial features "
              "declaration is required for every app, even one with no money features. Personal loan apps in India must be on "
              "the Reserve Bank of India's list of digital lending apps."},
    {"kind": "steps", "title": "The route to Google Play, for teams that choose it", "thread": "Phone app",
     "steps": [("Online, with https", "GitHub Pages gives you this, free"),
               ("PWABuilder", "Microsoft's free website pwabuilder.com: paste your link, get an Android package"),
               ("Link app and site", "Put the file assetlinks.json on your site, so Android trusts your app"),
               ("Play Console", "Closed test: 12 testers, 14 days. Then apply to go public")],
     "caption": "PWABuilder gives you a signing key: keep it private and backed up, and never put it in your repository.",
     "notes": "An Android package is the file a phone installs (Google Play wants an .aab file). assetlinks.json must sit at "
              "the root of the web address, in a folder named .well-known: on GitHub Pages that means the repository named "
              "yourname.github.io, with an empty file .nojekyll so the folder is published. If Google Play re-signs the app, copy "
              "the SHA-256 fingerprint from Play Console (Test and release, App integrity) into assetlinks.json too. From 2027 "
              "Google also requires verified developers for apps installed outside Play; a Play account is verified already."},
    {"kind": "cards", "title": "Before your app is in a store", "thread": "Phone app",
     "cards": [("Demo, not product", "Made-up CreditLens stays in closed testing. A public app must be a real, working service"),
               ("Privacy policy", "Play needs a privacy-policy link and a Data safety form. Both must be true"),
               ("Your name is public", "Your developer name and contact email appear on the store page"),
               ("Store rules", "Google's policies apply: no misleading claims, no fake reviews, no logos you do not own")],
     "notes": "Publishing an app that pretends to check real loans, with made-up numbers, would mislead the public: keep class "
              "demos in internal or closed testing. The Data safety form says what data the app collects and shares; a 'Book a "
              "demo' form collects names and emails, so say so (the DPDP Act applies too)."},
    {"kind": "mcq", **PLAY},
    {"kind": "mcq", **PLAY, "reveal": True, "answer": 1,
     "why": "New accounts need 14 days of testing with 12 testers, then Google's review. Never give Claude a card. "
            "And an app file sent on WhatsApp teaches customers a habit that scammers use."},

    # Legal and safety ---------------------------------------------------------------------------------------------------------
    {"kind": "section", "thread": "Founder's Corner", "title": "Stay out of legal trouble", "minutes": 12,
     "subtitle": "Excitement is not a licence"},
    {"kind": "cards", "title": "Rules for AI-made pictures and films", "thread": "Founder's Corner",
     "cards": [("Keep the label", "Never remove the AI watermark. Say on the page the film was made with AI"),
               ("Nothing real", "No real people, brands, logos, banknotes or famous landmarks; no real customers' documents"),
               ("Nothing private", "Never upload a customer's document or photo to make an image"),
               ("Google's rules", "Flow's terms and Google's list of banned uses apply. Google does not claim your film")],
     "notes": "Reproducing Indian currency notes is restricted by law, so keep banknotes out of every prompt. Famous landmarks can carry their own rules: Italy, for example, charges for commercial images of monuments such as the Colosseum. Google's terms say it "
              "does not claim ownership of what you generate, but its prohibited-use policy still applies."},
    {"kind": "table", "title": "Everything on your site needs a licence that allows business use", "thread": "Founder's Corner",
     "header": ["Thing", "Safe to use", "Never"], "widths": [2.2, 5.2, 4.6], "row_h": 0.6, "size": 15,
     "rows": [["Code libraries", "MIT, Apache, BSD, zlib. Keep their copyright notice", "GPL or AGPL code in a product you sell, unchecked"],
              ["Pictures, films", "Your own; made by you in Flow; CC0; CC BY with the credit shown", "Any picture from a Google image search"],
              ["3D models, textures", "Your own, or CC0 (Poly Haven, Kenney), or bought for business use", "A model taken from another company's site"],
              ["Fonts", "Open Font Licence (Google Fonts, Fontsource)", "A paid font copied from someone else"],
              ["Designs you admire", "The ideas: huge type, one subject, a scroll story", "Their layout, words, pictures or code"]],
     "notes": "CC0 means no rights reserved. CC BY means free if you credit the maker. Copying a design you admire, including a "
              "motionsites.ai template, is the commonest trap."},
    {"kind": "cards", "title": "Rules that apply because it is a finance website", "thread": "Founder's Corner",
     "cards": [("Claims", "No 'guaranteed', no promised returns, no '100% accurate'. A hero is an advertisement"),
               ("Logos", "No RBI, NPCI, UPI or bank logos without written permission. Never imply you are approved"),
               ("Made-up numbers", "Label every demo number as made up, as our case card does"),
               ("Personal data", "A 'Book a demo' form collects personal data: ask consent, say why (DPDP Act)")],
     "notes": "DPDP Act: India's Digital Personal Data Protection Act, 2023. SEBI also restricts how investment products are "
              "advertised. Before launch, ask a lawyer to read your site once."},
    {"kind": "cards", "title": "Privacy and access: two things a bank's team will check", "thread": "Founder's Corner",
     "cards": [("Third-party servers", "Fonts loaded from Google tell Google your visitors' IP addresses. For launch, host them yourself"),
               ("Motion and seizures", "Respect reduced motion. Never flash more than three times a second"),
               ("Keyboard and contrast", "Every button reachable with Tab, with a visible focus ring; text readable on the film")],
     "caption": "Try its 7 to 9 fixed or flagged most of these on our page.",
     "notes": "An IP address is the internet address of a visitor's device: personal data in many countries."},
    {"kind": "table", "title": "Tools we looked at and left out, and why", "thread": "Founder's Corner",
     "header": ["Tool", "Why it is not in this class"], "widths": [3.2, 8.8], "row_h": 0.5, "size": 14,
     "rows": [["Kling, Hailuo, Seedance, Wan", "Chinese-made video generators (course rule)"],
              ["Runway, Luma, Midjourney, Sora", "Free only as a short trial, then a paid plan"],
              ["Leonardo.ai (free plan)", "Leonardo owns what you make on the free plan, and it is public"],
              ["Video ShotCraft, HyperFrames", "Built for Chinese video apps / made by a company founded in Shenzhen"],
              ["Remotion", "Companies of 4 or more people pay; universities need written permission"],
              ["motionsites.ai", "A paid prompt library. Look for ideas; never copy its designs"],
              ["Lemo-Opuscar, Claude Animation Base, pixelfx, librosa", "Non-commercial guides, a mascot that is not yours, or not for a fintech site"]],
     "notes": "The course rule: only tools from known, reputable makers, not Chinese-made or of unknown origin, that cost students "
              "nothing beyond Claude Pro and whose terms let a startup use the results."},
    {"kind": "mcq", **WATERMARK},
    {"kind": "mcq", **WATERMARK, "reveal": True, "answer": 2,
     "why": "Removing it breaks Google's terms and hides that the film is AI-made. A small mark does not spoil a good page."},
    {"kind": "mcq", **COIN},
    {"kind": "mcq", **COIN, "reveal": True, "answer": 2,
     "why": "Public is not free. The model belongs to its maker. Claude can build a coin from simple shapes in one prompt."},

    # Wrap-up ------------------------------------------------------------------------------------------------------------------
    {"kind": "section", "thread": "", "title": "Wrap-up", "minutes": 5, "subtitle": "Check yourself, then make it yours"},
    {"kind": "compare", "title": "You are on track if…", "thread": "",
     "left": ("Your page", ["Opens with your own AI picture", "Plays its film as you scroll", "Looks tidy at phone size", "Installs as an app"], "good"),
     "right_col": ("You can explain", ["The flipbook: picture, film, frames, scroll", "Why the watermark stays",
                                       "What 'reduced motion' is for", "What Google Play would take"], "plain"),
     "notes": "Save your work if your folder is inside your team's repository: ask Claude: Commit these files with the message "
              "\"cinematic hero\" and push them. The frames folders are large: ask Claude to keep only the ones the page uses."},
    {"kind": "table", "title": "If you get stuck", "thread": "",
     "header": ["What you see", "What to do"], "widths": [5, 7], "row_h": 0.5, "size": 14,
     "rows": [["Flow says video is not available now", "Busy hours (7:30 to 10:30 AM India time). Try again later in the day"],
              ["Flow says you have no credits left", "You used today's 50. Use a teammate's account, or wait until tomorrow"],
              ["The page shows the picture, but scrolling does nothing", "Ask: The film does not play when I scroll. Check the frame file names and fix it"],
              ["It is slow, or the laptop gets hot", "Ask: Use frames/phone on every screen, and half as many frames"],
              ["The text is hard to read over the film", "Ask: Darken the film behind the text"],
              ["Chrome shows no install icon", "Open it from localhost, not as a file. Ask: Why can't Chrome install this page? Fix it"],
              ["Anything else", "Show the instructor your screen and the last thing Claude said"]],
     "notes": "Every Claude prompt can be run again safely: it only changes files in this folder."},
    {"kind": "ask", "title": "This afternoon: give your own product a hero like this", "kicker": "Your turn",
     "subtitle": "Your product's one object, your brand colours, the same ten steps. Make your Flow film after 10:30 AM.",
     "notes": "Ask each team: what is the one object that explains your product? A lens over ledgers, a shield over a wallet, "
              "a key over a vault? That object is their hero picture."},
]
