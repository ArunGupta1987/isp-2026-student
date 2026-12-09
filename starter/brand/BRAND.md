# Brand kit (example: replace with your own in Session 2)

A brand kit is the short set of decisions that make every page, slide, screen and post look like one company.
Write it once (Session 2, Founder's Corner; your screens and website use it from Session 9), keep it in the
repository, and point Claude Code at it: *"Follow brand/BRAND.md and use brand/tokens.css."*

## 1. Name and promise
- **Name:** [your product's name] (check it before you print anything: see section 7)
- **Promise (one line):** [what changes for your user, in one line]
- **Who it is for:** [your target user]

## 2. Voice
- Plain, precise and calm, like a senior analyst. Short sentences. Numbers with their source.
- **Never claim what you have not proven.** Results from synthetic data are labelled "synthetic"; pilot results are
  labelled with the pilot. No "guaranteed", no "100% accurate", no "replaces your analysts".
- Say what a person still decides.

## 3. Logo
*The logo, colours and fonts below are the course example (the Detective Agent's). Replace them with your own.*

- `logo.svg`: a lens over an evidence network; one link verified (green), one contradiction (red, dashed).
- Clear space around it: at least the height of the lens handle. Smallest size: 24 px on screen.
- Use it on the dark ink background or the light paper background. Never stretch it, recolour it or add effects.
- Made by Claude as hand-written SVG: ask Claude Code *"Design a simple SVG logo for <name>: <idea>. Use only these
  colours: ... Keep it legible at 24 px."*

## 4. Colours (`tokens.css`)
| Name | Hex | Use |
|---|---|---|
| Ink | `#0B1220` | Dark backgrounds, body text on light |
| Paper | `#F6F4EF` | Light backgrounds, text on dark |
| Signal (turmeric amber) | `#E8A33D` | The accent: buttons, highlights, the logo ring |
| Verify | `#2BB673` | Verified, confirmed, safe |
| Alert | `#E5484D` | Contradictions, overruled, risk |
| Mist | `#8A93A6` | Secondary text on dark |
Check every text/background pair for contrast (WebAIM's free contrast checker; aim for 4.5:1 or more).
Free helpers for choosing a palette: Coolors and Realtime Colors.

## 5. Type
- **Space Grotesk** for headings, **Inter** for text. Both free (SIL Open Font License), self-hosted through
  Fontsource, so no font requests go to Google from your site.

## 6. Imagery
- 3D glass and light over a network of evidence; real product screenshots with synthetic data; no stock photos of
  handshakes. AI-generated images and voices are labelled as AI-generated.

## 7. Before you use the name
- Search the Indian trademark register (IP India's public search) and the MCA company names for conflicts, check the
  domain and social handles are free, and decide with your teammate. A name change is cheap now and expensive later.
