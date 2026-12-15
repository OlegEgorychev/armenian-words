# Բառեր — Armenian words trainer

A small web app for learning Armenian vocabulary, inspired by LinguaLeo and Duolingo. It is one `index.html` file plus the dictionary `words.json` and the keyboard layouts `keyboards.json`, with no build step and no dependencies, and it works in any browser on phone or desktop. It can be installed on the home screen and works offline.

**Open the app:** https://olegegorychev.github.io/armenian-words/

The interface is available in **English and Russian**. Use the RU / EN button in the top-right corner to switch.

## Exercises

| Exercise | What it trains |
|---|---|
| 🎯 Daily lesson | one tap for today: due reviews + the letters of the current letter-path step (or, with the plan off, the 3 letters that unlock the most words) + 3–5 new words (≈10–15 min) |
| ⚡ Brainstorm | 5 new words go through every stage in a row: intro → word-translation → translation-word → reading → builder → writing |
| 🇦🇲 Word → translation | reading and understanding |
| 🔎 Translation → word | recognising the spelling among similar words |
| 👁 Reading | picking the right transcription (pure letter reading) |
| 🧩 Builder | assembling the word letter by letter (the first wrong letter is forgiven, the second one fails the attempt); tap tiles or type — Armenian layout, or by sound in Latin/Cyrillic (`t` → տ/թ; the matching tile is picked) |
| ✍️ Writing | typing the word on an Armenian keyboard from its translation |
| 🎧 Dictation | typing the word from its transcription (spelling) |
| 🖊️ Handwriting | draw letters with finger or mouse on a lined pad: trace the model first, then write from memory and compare with the model (self-graded). Print or handwritten script |
| Աա Letters | first pick the letters (tap to add / remove, “+ next 5”), then: alphabet trainer in the style of [chev.me/armenian](https://chev.me/armenian/): letter → pick its transliteration out of 5, 15 questions |
| 🔁 Review | smart spaced repetition of learned words (FSRS): easy words come back rarely, hard ones often |
| 💪 Tricky words | only the words marked *Struggling*: up to 10, two different exercises each |

A word counts as **learned** once it is answered correctly on the first try in all five core exercises. After that it moves into spaced-repetition review.

### Spaced repetition (FSRS, since 0.6.9)

Review uses the [FSRS-5](https://github.com/open-spaced-repetition/fsrs4anki/wiki/The-Algorithm) algorithm with its default parameters. Every learned word keeps:

- `stb` — stability: days until the chance to remember it drops to `FSRS_RETENTION` (90 %);
- `dif` — difficulty from 1 to 10;
- `rv` — time of the last review; `lap` — how many times it was forgotten after being learned.

There are no grade buttons: the app grades each word for the whole session itself — **forgot** (any mistake, or the word was set aside), **hard** (a hint or an answer slower than `SLOW_MS`), **easy** (a typed exercise faster than `FAST_TYPED_MS` and every choice answer faster than `FAST_CHOICE_MS`), otherwise **good**. The next review is when the chance to remember falls to 90 %, at most `FSRS_MAX_DAYS` (365) days, with a ±5 % spread. A newly learned word starts at about 3 days (about 1 day if it had mistakes while learning).

`lvl` and `next` are still stored: `next` is the due date, `lvl` (1–7) now follows the stability (`LVL_STB`: 2, 5, 10, 21, 45, 90 days), so statuses and badges work as before. Words learned before 0.6.9 get FSRS values from their old ladder step on their first review; their due dates are not moved. When two devices disagree, the record with the later `rv` wins. All numbers are in one block at the top of the script in `index.html`.

## ⌨️ Keyboard trainer

The **Keyboard** tab (bottom bar) teaches where the Armenian letters are, so you can type without looking. It goes from one letter to whole words:

| Exercise | What happens |
|---|---|
| 🔍 Explore | press or tap any key: the letter big, its name and sound (audio if your device has an Armenian voice), the Shift character. No scoring |
| 🎯 Find the key | a letter on the screen, press its key. A wrong key flashes red; after 2 mistakes the row lights up, after 3 the key itself. Letters you miss or find slowly come up more often |
| 🙈 Blind find | the same, but the keys have no labels |
| ⌨️ Type the word | an Armenian word (short, frequent words first), typed letter by letter; a wrong key flashes and does not move on. The translation appears when the word is done |
| 💬 Type the translation | the RU/EN translation, you type the Armenian word. **Counts as a word repetition**: a due word gets the same step as in Review (≤ 1 wrong key = correct), a word that is not learned yet counts as the Writing exercise. "Show the word" if you don't know it |

- Drills use only your **learned letters** (setting: "All 39"). If they make fewer than 5 suitable words, the typing drills explain this and show which letters to learn next.
- Sessions of 10 / 20 / 40 items; the result screen shows accuracy, letters per minute and the 3 weakest letters.
- Settings: key labels (all / learned only / none), Latin letter in the key corner.
- The Keyboard tab shows overall accuracy, best letters-per-minute and a **heat map** of the keyboard (green = confident, red = weak).
- **Works without the Armenian layout installed:** a physical keyboard is read by `KeyboardEvent.code` (the key's position), so an English layout is fine. On phones you tap the on-screen keys; no text field is used, so the system keyboard never opens.
- **Special cases:** `ու` is two keys (ո = W, then ւ = U; ւ is also on 6). `և` has its own key, 7. Armenian marks are in Explore only: full stop `։` = Shift + `;`, `՝` = `` ` ``, `՛` = `'`, `՞` = Shift + `/`, and `.` gives `․` (միջակետ).

**Progress.** Per-letter stats are stored in `S.kb` (`{n: correct presses, e: wrong presses, rt: average ms, d: last practised}`), settings in `S.kbSet`, the best speed in `S.kbBest`. They are written once at the end of a session (not on every key press) and synced letter by letter like words. Old exports without these fields import fine. XP counts toward the daily goal and streak. Balance numbers (`KB_XP`, `KB_MIN_WORDS`, `KB_MAX_WORD`, `KB_OK_SLIPS`, `KB_HINT_ROW`, `KB_HINT_KEY`…) are at the top of the *Keyboard trainer* block in `index.html`.

### Layout source and adding a layout

The default layout is **Armenian Phonetic (Windows)**, taken from Unicode CLDR: [`keyboards/windows/hy-t-k0-windows-phonetic.xml` (release-42)](https://github.com/unicode-org/cldr/blob/release-42/keyboards/windows/hy-t-k0-windows-phonetic.xml). Note: the macOS "Armenian – HM QWERTY" layout is different (e.g. J = ձ, Y = յ, Q = ճ on macOS).

Layouts live in `keyboards.json` (`layouts` array: `id`, `name` RU/EN, `source`, `rows` = key codes as drawn, `keys` = `{code, iso, lo, up}`). To add one:

1. Take an authoritative CLDR keyboard file (older CLDR releases have `keyboards/windows|osx|android/…`).
2. `python3 tools/cldr2json.py <file.xml> keys.json` — converts it into the `keys` list.
3. Add a new entry to `layouts` with a unique `id`, `name`, `source` and `rows`, then bump `APP_VERSION`.
   With more than one layout a "Layout" selector appears in the Keyboard settings.

## Word pictures (since 0.6.10)

About 340 concrete words (food, animals, body, people, weather, transport, things at home, colours) have a small picture: an emoji in the `emo` field of `words.json`, or in the 5th column of the built-in `RAW` list in `index.html` for words that are not in `words.json`. Abstract words (*reason*, *decision*) have no picture on purpose: a vague picture confuses more than it helps.

- The picture is shown on the new-word card, next to the translation in exercises where the translation is the question (Translation → word, Builder, Writing, Keyboard "Type the translation") and in the dictionary list.
- Where the Armenian word is the question (Word → translation, Reading, Dictation) the picture appears only after the answer, so it never gives the answer away.
- It can be turned off in *⚙️ Settings → Word pictures*.

## 🎨 Theme and colours (since 0.6.13)

- **Theme:** the 🌗 / ☀️ / 🌙 button in the header cycles *System → Light → Dark*; also in *⚙️ Settings → Theme*.
- **Colours:** *Pastel* (default: Notion-like warm-grey paper and white cards, one orange accent, soft flat tints on big cards) or *Classic* (the original orange). Each has a light and a dark version.
- Both settings are saved in progress and sync between devices. All colours are CSS variables on `:root`, switched by `data-theme` and `data-pal` on `<html>`.

## 📊 Statistics (since 0.6.11)

Home → *Progress* → **Statistics**. Everything is built from data the app already keeps (no new synced fields):

- **Summary:** current streak, best streak ever, days practised, total XP.
- **XP in 30 days:** a bar per day with the daily-goal line; dark bars = goal met. Below: the 30-day total, the average per day and how many times the goal was met.
- **Practice calendar:** the last 18 weeks, one square per day (Monday at the top). The brighter the square, the more XP: some XP / goal met / twice the goal. Tap a bar or a day to see its date and XP. It uses the *current* goal, because goals of past days are not stored.
- **Words with mistakes:** the 10 words with the most mistakes of all time (`err` of each word). Tap a word to open its card; *Practise these words* starts a training with up to 10 of them that are in the current word set and use learned letters, with two different exercises each (like 💪 Tricky words).

## Word statuses and the mistake limit

Every word has a status, shown as a coloured badge in the dictionary (with a status filter) and on the session summary:

| Status (EN / RU) | When |
|---|---|
| New / Новое | never shown |
| Learning / Учу | shown, not all five exercises passed yet |
| **Struggling / Не выучено** | set aside by the mistake limit (see below) |
| Due / Пора повторить | learned and its review date has come |
| Learned / Выучено | learned, review date not yet |
| Mastered / Закреплено | review level 5+ (stability 21 days or more) |

**Mistake limit in a session.** A word can no longer drag a session on forever:

- a missed task comes back **3 tasks later**, not right away (so it tests memory, not the answer you just saw);
- **2 mistakes on the same task** → that task is removed;
- **3 mistakes on one word** in a session → all its remaining tasks are removed and the word becomes *Struggling* ("Let's set this word aside for now"). If it was the word's last task, it is set aside too;
- exercises the word already passed are kept: next time it continues from where it stopped;
- a word that fails in Review goes back to review level 1 and is due tomorrow;
- a correct answer on a retry gives half XP (rounded down);
- the progress bar shrinks when tasks are removed.

**How Struggling words come back:** up to 2 of them join each Brainstorm / daily lesson, they make up at most 30% of a single-exercise training, and the 💪 *Tricky words* training (also the red-counter **My mistakes** card on the home screen) practises only them. **Two mistake-free sessions in a row** (or passing all five exercises) clear the status. The summary screen lists the words set aside; tap one to look at it calmly, without a test.

**Letters follow the same mistake limit** (letter quiz, handwriting, letters in the daily lesson): a missed letter question comes back 3 tasks later, 2 mistakes on the same question remove it, 3 mistakes on one letter set it aside until the next session. Nothing is saved for a set-aside letter (no Struggling status); its mistakes already lowered its mastery.

All balance numbers (`MISS_PER_TASK`, `MISS_PER_WORD`, `RETRY_GAP`, `BUILD_SLIPS`, `HARD_EXIT`, `HARD_IN_NEW`, `HARD_SHARE`, `HARD_MAX`, `retryXP`) are in one block at the top of the script in `index.html`. New fields per word (`seen`, `hard`, `hardAt`, `okSes`) are added on first use, so old progress and old exports keep working. Letter exercises are not affected.

## Letter path (learning letters by a plan)

With *Learn letters by the plan* on (the default), you don't pick letters yourself. The 39 letters are split into **13 steps of 3** (`PATH` in `index.html`):

`ա մ ի` → `հ ր ն` → `ս կ ե` → `լ տ պ` → `ո վ յ` → `ու ք դ` → `գ թ ց` → `ղ բ շ` → `խ զ ծ` → `ռ ջ ժ` → `չ փ ձ` → `և ը ճ` → `օ է ֆ`

- The *Alphabet* tab shows the current step, a *Learn step N* button (a letter quiz on the step's letters that are not learned yet) and the whole route. A step is done when all its letters are learned (✓); the next step opens by itself.
- The order comes from `tools/letter_path.py`: each new letter is the one that unlocks the most common words (top-500 words weigh more), with a small look-ahead; look-alike letters never share a step. After 12 letters ≈210 words are open, against ≈120 with the plain frequency order.
- The step is counted for the current script (print or handwritten). Words still unlock by learned print letters, as before.
- The daily lesson, the Handwriting training and *+ next 5* follow the plan. Turn the switch off to pick letters by hand as before.

## Letter mastery (fill on the alphabet cards)

Every letter has a **mastery score from 0 to 100**, kept separately for print and handwritten letters. In the Alphabet tab the card fills from the bottom up to that percentage, so one look at the grid shows weak and strong letters. The ✓ and green border still mean "learned" (that is what unlocks words); the fill shows how solid the letter is. Tap a letter to see "Mastery: 64% · practised 3 days ago".

| Event | Mode | Points |
|---|---|---|
| Letter quiz (letter → transliteration), correct | print | +10 |
| Handwritten letter reading quiz, correct | handwritten | +10 |
| Handwriting from memory, "Got it" | mode of the exercise | +12 |
| Handwriting by tracing, "Got it" | mode of the exercise | +6 |
| Word → translation / Translation → word / Reading, correct | print | +3 to each unique letter of the word |
| Builder / Writing / Dictation, correct | print | +5 to each unique letter |
| Wrong answer in a one-letter exercise (quiz, "Doesn't match") | — | −5 |
| Wrong tile in the Builder | print | −3 to the letter that should have been placed |
| Wrong word in Writing / Dictation | print | −3 to the first letter that differs |
| Wrong translation choice / reading, "I don't know" | — | 0 |

Rules: at most **+25 per letter per mode per day** (so 100% takes at least 4 days); the same word answered correctly a 2nd time in one session gives half the points, the 3rd time and later nothing; a letter that appears twice in a word counts once; ու and և are letters of their own; the score stays between 0 and 100. "✓ I know the selected" raises the score to 30, "✗ Forgot the selected" resets it to 0. A letter not practised for **7 days** turns grey-olive ("rust") and keeps its percentage; one correct answer brings the colour back. **💪 Train weak letters** preselects the 5 learned letters with the lowest score (rusty ones first) in the letter list. Future letter levels will be derived from this scale: 20/40/60/80/100% = levels 1–5.

All numbers are in the `MASTERY` object in `index.html`. The scores live in a new progress field `S.lm` (`{print:{'ա':{m,day,today,seen}}, hand:{…}}`). On first start, and when importing an old export, letters that are already learned get a starting score from their answer history (10 × correct − 5 × wrong, at least 30, at most 100); unlearned letters start at 0. Each letter is synced on its own; when two devices disagree, the more recent practice wins.

## Alphabet first: words only from learned letters

The Alphabet tab works like [chev.me/armenian](https://chev.me/armenian/) by Oleg Kalachev:

- 39 letter cards sorted **by frequency** (ա ն ր ո ե ի մ ու կ տ…) or alphabetically, with upper/lower case toggles
- tap letters to select them, then **Train selected**. If you select fewer than 15 letters, the quiz cycles through them (up to 3 rounds)
- every letter has a unique transliteration (`'` marks aspirated sounds: թ t', ց ts', չ ch', փ p', ք k'; ռ is rr)
- a letter becomes **learned** after 3 correct answers in a row, or you can mark the letters you already know with “✓ I know selected”

**Print / Handwritten.** The Alphabet tab has two modes. *Handwritten* shows the school cursive forms (the way Armenian is written by hand), with its own quiz and its own progress. Both modes have a **✍️ Handwriting** button that opens the drawing exercise for the selected letters (or the next 5 unlearned ones).

With **“Only words made of learned letters”** turned on (default), every word exercise except Review uses only words whose letters are all learned. The Alphabet tab shows which letters to learn next to unlock the most words (until you know any letters, this card sits on top of the home screen), and the dictionary shows 🔒 with the missing letters.

## Dictionary: 2000 most frequent words

- **2068 words** with Russian and English translations: the 2000 most frequent words of Eastern Armenian (`words.json`) plus 68 everyday words from the original list (greetings, food, animals: բարև, լավաշ, խորոված…)
- every word has a **frequency rank** (1 = most frequent), a **part of speech** and a **level**: Top 500 / 1000 / 1500 / 2000
- **new words come in frequency order** — the most useful words first. In Settings you can switch to "By topic"
- **filters**: level and part of speech (nouns, verbs, adjectives, adverbs, pronouns, function words). On the home screen they sit behind one *Word set ▾* button (a bottom sheet) and apply to all exercises; the dictionary has one compact row of drop-downs instead: status (default "📌 In progress"), level and sorting (by frequency, A–Z, by topic); it has no part-of-speech filter. The dictionary list shows 30 words per page with *Show 30 more*; each word is one line, and tapping it opens the details (topic, part of speech, rank, missing letters, reset). They combine with "Only words made of learned letters"
- the Dictionary tab shows progress per level (folded block "Progress by level"): "Top 500: 37 / 500 learned"; the home screen shows one line for the first level not finished yet
- 14 topics from the original list are kept (basics, common words, family, food, home, city, nature, animals, body, colours & qualities, time, verbs, study & work, misc); new words are in the topic "Other words"
- **numbers** are split into 6 sets from easy to hard: *Numbers 1: 0–10*, *Numbers 2: 11–20*, *Numbers 3: tens* (30–100), *Numbers 4: big & parts* (1000, million, billion, ½, 1½, ¼), *Numbers 5: compound* (21, 25, 35, 99, 200, 500, 2000), *Numbers 6: ordinals* (1st–10th). Translations show the digit, e.g. "four (4)"
- words appear early: with the 8 most frequent letters learned (ա ն ր ո ե ի մ ու) about 28 words are available, with 10 letters about 90, with 15 letters about 390, with 20 letters about 720

**Where the frequency comes from.** Rank = 0.5 × lemma frequency in the [UD Armenian-ArmTDP](https://universaldependencies.org/treebanks/hy_armtdp/) corpus + 0.5 × frequency in OpenSubtitles ([hermitdave/FrequencyWords](https://github.com/hermitdave/FrequencyWords)), both per million words, followed by manual cleanup (proper nouns, junk). The corpus is mostly news and literature, so the list includes some bookish words. Transcription is letter-by-letter.

## Features

- Transcription in Latin (English mode) or Cyrillic (Russian mode)
- Add your own words (topic “My words”); their transcription is generated automatically
- **Home screen order:** today's goal and streak → 🎯 Daily lesson (the one main button) → the *Word set ▾* button (a summary of the chosen topics, level and part of speech plus the word count; tap opens a bottom sheet with the filters) → exercise tiles → a compact *Progress* block (alphabet and frequency dictionary, one line each; tap to open the full card).
- XP, daily goal and day streak 🔥: the home screen shows a goal ring (today's XP / goal, with "N XP to go — about M min"), the streak counter and the last 7 days; a day counts toward the streak only when its XP reached that day's goal. The goal of every day is kept in `S.gd` (synced), so changing the goal does not rewrite past days; days from before 0.6.21 keep the old rule (any XP). Result screens show how the session moved the goal and the streak. The minutes hint uses `XP_PER_MIN` in `index.html`. The daily goal is picked from four presets (`GOALS` in `index.html`): Easy 10 XP, Regular 20, Serious 30, Intense 50. A new user is asked on the home screen; later the goal is changed by tapping the goal ring or in ⚙️ Settings.
- On-screen Armenian keyboard with sound hints; a physical Armenian keyboard layout also works
- Hotkeys: `1–5` pick an option · `Enter` continue / check · `Enter` with no answer = “I don't know” (also `Shift+Enter`) · `Tab` show transcription (translation in Dictation) · `→` next letter hint · `Backspace` delete
- Audio playback if the system has an Armenian voice (many devices don't; the button is hidden then)
- Export / import progress as JSON (progress is stored in the browser's localStorage)
- **Install and offline (PWA):** on a phone, open the app and choose “Add to Home Screen” (Safari: Share → Add to Home Screen; Chrome: ⋮ → Install app). After the first visit it works without internet

## Adding words

Add an entry to the `words` array in `words.json`:

```json
{ "id": "ծիծաղ", "hy": "ծիծաղ", "ru": "смех", "en": "laughter", "pos": "noun",
  "translit": { "ru": "цицагх", "en": "tsitsagh" }, "rank": 2001, "posRank": 911, "level": 4 }
```

- `id` must be the Armenian word itself (progress is saved under it), all lowercase
- `pos`: `noun, verb, adj, adv, pron, num, adp, conj, part, intj`
- `rank`: overall frequency rank; `posRank`: rank within the part of speech; `level`: 1 = ranks 1–500, 2 = 501–1000, 3 = 1001–1500, 4 = 1501–2000
- Cyrillic transcription conventions: `h` = հ, `х` = խ, `гх` = ղ, `ы` = ը
- Hand-picked words that are not in the frequency list get `"extra": true` and no `rank` / `posRank` / `level` (the "Top N" filter skips them)

A word that should have a topic can also go into the `RAW` constant in `index.html` (`armenian | russian | english | russian transcription` under a `# Topic | Topic` line). If the same word is in both, the translation comes from `words.json` and the topic from `RAW`. After changing files, bump `APP_VERSION` in `index.html` so installed apps refresh their offline copy.

## Running locally

The app loads `words.json` with `fetch()`, which browsers block for files opened straight from disk (`file://`). Start a small local server in the project folder and open http://localhost:8000:

```
python3 -m http.server
```

## Cloud sync

Signing in is optional. Press 👤 (or ⚙️) at the top → "Sign in with Google", and progress is kept in Firebase (Firestore document `users/{uid}`) and merged across devices: every change carries a timestamp and the newer one wins, piece by piece. The practice log (⚙️ Settings → Export practice log) is stored in the same document as a separate `log` field and joined across devices. Access rules live in [`firestore.rules`](firestore.rules) and are pasted into Firebase console → Firestore → Rules. The Firebase config in `index.html` is public by design; the rules and the authorized domain (`olegegorychev.github.io`) are what protect the data.

## Version and roadmap

Current version: **0.6.24** — see [CHANGELOG.md](CHANGELOG.md). Every finished backlog task bumps PATCH, finishing a milestone bumps MINOR, and **1.0.0** ships when the whole backlog is done.

| Version | Milestone | Tasks |
|---|---|---|
| 0.5.0 | Baseline | everything built before versioning |
| **0.6.0** | Every day | ✅ Daily lesson · ✅ dictionary moved to `words.json` (2000 words) · ✅ Enter without an answer = "I don't know" · ✅ PWA (install + offline) · ✅ Keyboard trainer |
| **0.7.0** | Memory and sound | ✅ emoji for words (moved from 0.6.0) · ✅ smart spaced repetition (FSRS) · recorded mp3 audio · listening exercise · ✅ statistics · ✅ word statuses and "hard words" · ✅ "My mistakes" card |
| **0.8.0** | Everywhere | ✅ cloud sync (Google sign-in) · reminders (push) · own words: edit + RU/EN · CSV/Anki import · topics for life in Yerevan |
| **0.9.0** | Living language | phrases and short sentences · "Expressions" exercise · grammar mini-lessons · reading real signs |
| **1.0.0** | Release | AI conversation practice · citizenship exam track · Android app in Google Play · promotion in Armenian communities |

## Credits

- Alphabet trainer idea: [chev.me/armenian](https://chev.me/armenian/) by Oleg Kalachev
- Handwriting font **Arti** by Khajag Apelian for the Hamazkayin Armenian Educational and Cultural Association (2016), free for personal and commercial use, embedded in `index.html` with author credit
