# Agents that discover: Claude Code for scientific discovery

**The hour in one line:** a discovery is not an answer but a method for checking one. Students run that method twice with
Claude Code: on six rows of disguised data, and on an open problem with no known answer. About 60 to 70 minutes, ten short prompts.

**The loop that runs through it:** guess many, test with a judge, keep and vary, repeat it on new data, ask whether it is new.

| Part | What students do | What they see |
|---|---|---|
| 1 Remember, or discover? | A helper finds a formula in six unnamed rows, then predicts two it has never seen | The law of the planets, found without knowing they are planets |
| 2 An open problem | Place five bank branches in a made-up district; twelve ideas; a scoreboard; then change the rules | 5.58 km, then 4.63 km, then 0.79 km |
| 3 Is it true? Is it new? | Repeat on a second district; search the web | The result holds; the idea is twenty years old |

## The answer to "how do agents think outside the box?" (slides 25, 33 and 35)

Three things, each shown with a real result:

1. **Borrow another field's box.** Ask twelve kinds of expert, not one "best idea" (slide 25). Ours gave eight plans inside the
   rules and four that questioned the rules.
2. **Write down the surprises.** The last line of step 7 asks for a file of anything unexpected (slide 33). Ours noticed that the
   plan with the worst score at the start finished first after small changes.
3. **Change the box, openly.** When searching inside the rules stops paying, question a rule, say which one, and pay a fair price
   (slide 35). Ours replaced five branches with fifty agents in village shops.

And the guard against the wrong kind of outside-the-box (slide 38): the agent also proposed counting anyone within 5 km as 0 km.
That changes the ruler, not the world.

## Before class (20 minutes)

1. Make an empty folder `C:\dev\discover` (Mac: `dev/discover` in your home folder).
2. Open the Claude app, click the **Code** tab, choose that folder, and do steps 1 to 10 once yourself.
3. Write down your own numbers: your district is made by chance, so they will differ from ours. That is part of the lesson.
4. Empty the folder again.

Type everything in the Claude app, Code tab. When Claude asks for permission, click **Allow**.
If a step fails in class, show the next slide: it has our result. Our files are in `rehearsed-copy`.

## The steps

### Part 1: a law from six rows of data

Do not say what the table is until slide 17.

### 1. Save the data (slide 10)

Take a picture of the table on slide 8 (Windows + Shift + S; Mac: Cmd + Ctrl + Shift + 4), paste it into Claude (Ctrl + V;
Mac: Cmd + V) and type under it:

```text
Save this table as mystery.csv.
```

**You should see:** a new file, `mystery.csv`, with six rows. **If the picture will not paste,** type the rows:
`A,2.83,9.9`  `B,5.28,25.2`  `C,7.30,41.0`  `D,11.13,77.1`  `E,37.98,486.3`  `F,69.62,1207.7`

### 2. Find the law (slide 12)

```text
Start a Haiku helper, with code. It sees only mystery.csv.
It finds a formula that links x and y. It tries several kinds
and reports each one's error. It must not guess what the data is.
```

**You should see:** a list of formulas with their errors. **Ours (slide 13):** ten kinds tried in 40 seconds. A straight line
missed by up to 513%; the winner was `y = 2.08 × x^1.5`, missing by at most 0.1%. The helper said it could not tell what the
data was.

### 3. Predict two rows it has never seen (slide 15)

```text
Ask it to predict y for x = 140.09 and x = 219.51.
Then compare with the true values: 3,444.5 and 6,756.8.
```

**You should see:** two predictions and how far off they are. **Ours (slide 16):** 3,446.9 and 6,760.7; errors of 0.07% and 0.06%.

**Then reveal (slide 17):** A to F are Mercury, Venus, Earth, Mars, Jupiter and Saturn; x is the distance from the Sun and y the
length of the year, in units we invented (distance in astronomical units times 7.3; years times 41). The law is Kepler's third law
(1619). The two unseen rows are Uranus (found in 1781) and Neptune (1846).

### Part 2: an open problem

### 4. Make the world and the judge (slide 22)

```text
Make villages.csv: 200 made-up villages in a district 60 km across,
with the people in each, in uneven clusters. Write score.py: for a
plan of 5 bank branches, the average distance a person travels to
the nearest one. Draw the villages as map.html.
```

**You should see:** `villages.csv`, `score.py` and `map.html`. Double-click `map.html`. **Ours:** 30 seconds; 146,870 people.

### 5. Plan 0: the obvious answer (slide 23)

```text
Plan 0: put the 5 branches in the 5 biggest villages.
Score it. Start scoreboard.md with it. Draw it on the map.
```

**You should see:** a score in km and the first line of `scoreboard.md`. **Ours (slide 24):** 5.58 km.

### 6. Twelve guesses, no testing yet (slide 26)

```text
Give me 12 different ways to cut that distance, each from a
different kind of expert: a geographer, a postman, an ant
biologist, a shopkeeper and eight more. One line each.
Save them as ideas.md. Do not test anything yet.
```

**You should see:** `ideas.md`, twelve lines. **Ours (slides 27 and 28):** eight keep the rules; four change them, one of which
(the lawyer) bends the judge. **Ask:** which of yours break the rule of five fixed branches?

### 7. Test them all, then improve the best (slide 30)

```text
Test every idea that keeps the rules: 5 branches, fixed places.
Score each with score.py and add it to scoreboard.md, best first.
Then improve the best plan by small changes until it stops improving.
Write anything that surprises you in surprises.md.
```

**You should see:** a scoreboard and `surprises.md`. **Ours (slides 31 to 33):** about a minute. Best plan 4.63 km, 17% shorter
than Plan 0. Six of the eight ideas beat Plan 0; 5,000 random plans did not; an even spread scored 10.95 km, the worst by far.

### 8. Change the rules, at a fair cost (slide 36)

```text
Now two ideas that change the rules. Add them to a copy, score2.py,
at a fair cost: the same budget as 5 branches. Score them.
Add them to scoreboard.md, marked "new rules".
```

**You should see:** two more lines on the scoreboard, marked "new rules", with the assumptions written down.
**Ours (slide 37):** fifty agents in village shops, 0.79 km; twenty-five vans, 0.12 km. **Read the assumptions aloud** and let the
class argue (slide 38): our agent priced a shop agent at a tenth of a branch, said that agents give no loans, and warned that
distance flatters the vans, which are in a village one day in five.

### Part 3: is it true? Is it new?

### 9. Repeat it on a second district (slide 41)

```text
Make a second district, villages-2.csv, different from the first.
Run the best old-rules method and the best new-rules method there.
Do they still win?
```

**You should see:** a small table. **Ours (slide 42):**

| Plan | District 1 | District 2 |
|---|---|---|
| Plan 0: the five biggest villages | 5.58 km | 5.80 km |
| Best plan, five branches | 4.63 km | 5.19 km |
| New rules: 50 village agents | 0.79 km | 0.97 km |

### 10. Search: is it new? (slide 44)

```text
Search the web: has our best new-rules idea
been tried in real life? Three sources, one line each.
Was our idea new?
```

**You should see:** three sources and a plain verdict. **Ours (slide 45):** not new. Brazil has used correspondents in shops and
post offices since about 2000; India's Reserve Bank allowed business correspondents on 25 January 2006, and the Finance Ministry
counted 17.36 lakh of them in July 2026. **Open one link yourself** on the right screen.

## If you get stuck

| You see | Type or do this |
|---|---|
| The picture will not paste | Type the six rows of the table |
| The helper says "these are planets" | Good eyes. Ask it to show the errors anyway; the method is the lesson |
| Your numbers differ from ours | They should: your district is different |
| The folder is full of files | That is normal. Watch `scoreboard.md`, `surprises.md` and the maps |
| The best plan changed after "improve" | That is the first surprise on slide 33 |
| A new-rules score looks too good | `Which rule did you change, and at what cost?` |
| Claude cannot search the web | Skip step 10 and use our result |
| Anything else | Raise your hand |

## The real results on slides 3 and 4, with their cautions

Say the cautions aloud. Checked on 21 December 2026.

| Slide | Claim | Caution |
|---|---|---|
| 3 | AlphaEvolve multiplied two 4 by 4 grids of complex numbers in 48 steps (May 2025) | Google DeepMind's own report |
| 3 | Claude raised the proven share of zeros on the critical line from 41.6% to 67.2%, in two Claude Code sessions (August 2026) | Anthropic's report; checked by mathematicians and by a proof checker |
| 3 | About 950 Claude agents spotted an unusual enzyme system in gene data in 21 hours (September 2026) | Human scientists did all the lab work; its job in the cell is unknown; some biologists call such a find routine, and one team says it saw the pattern first |
| 4 | "Ten open maths problems solved" (October 2025) | The model had found existing papers; the post was deleted |
| 4 | A study of AI in a materials lab (2025) | MIT said it had no confidence in the data |
| 4 | An "AI scientist" | An independent review found that 42% of its experiments failed on coding errors |

**Do not present as settled:** the proofs of very famous problems announced in late 2026. They had not finished independent
checking when this deck was written.

## What we tried, and what we did not (for the instructor)

- **Rehearsed on 21 December 2026** on Windows 10. A helper Claude (Sonnet) played the student's session and typed all ten prompts
  as they are here, in order, in one folder; it started the Haiku helper itself. Every number on the slides is from that run.
- **Step 1 was not done with a picture.** The helper was given the table as text. Try the paste yourself once.
- **The recall test on slide 7** is a separate run: a Haiku helper with no tools, given the six planets by name, answered
  "Kepler's third law" at once.
- **The judge was checked a second way.** A separate few lines of code gave the same scores as `score.py`.
- **The prices in step 8 are the agent's guesses,** not facts: a shop agent at a tenth of a branch, a van at a fifth. With other
  prices the numbers change. The class is meant to argue about this.
- **Step 10's sources were seen in search results, not opened.** The Indian facts on slide 45 were checked separately against
  the Reserve Bank's circular and a newspaper report of the Finance Ministry's figures.
- **The agent leaves about 35 files in the folder,** many of them plan files. Tell students to watch three: the scoreboard, the
  surprises and the maps.
- **Step 9's wording is loose.** "The best old-rules method" turned out to be a different method in each district; the helper
  ran every method and kept the best, which is a fair reading.
- **Not tried:** a person typing in the Claude app; a Mac; a district of a different size; and any of the full-size systems on
  slide 50.
- **This is a method lecture.** Nothing here discovers anything new to the world, and slide 48 says so: four checks out of five.
