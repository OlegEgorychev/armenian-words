# Changelog

The app follows [Semantic Versioning](https://semver.org/). The current version is shown at the bottom of the home screen and is stored in `APP_VERSION` in `index.html`.

How versions move until 1.0.0 (see the roadmap in the README):

- every finished backlog task bumps **PATCH** (0.5.0 → 0.5.1 → 0.5.2 …);
- finishing the last task of a milestone bumps **MINOR** to that milestone (… → 0.6.0);
- bug fixes bump **PATCH**;
- **1.0.0** is released when the whole backlog is done.

## [0.6.27] — 2026-12-16

Fixes found by analysing the practice log of 9–16 December.

### Fixed
- **A keyboard training closed before the end is now marked `quit` in the practice log**, like the other trainings. Before, a session left at 3 of 20 looked the same as a finished one.

### Added
- **The practice log records which option you picked on a wrong answer** (`ans`) in the letter quiz and in the choice exercises (Word → translation, Translation → word, Reading). This shows which letters you really mix up (for example ժ and ջ) instead of guessing it.
- **The log legend explains every field**, including `v`, `kind`, `t`, `start`, `end`, `ev`, `goal`, `xp` and the old `estSecPerTask`.

## [0.6.26] — 2026-12-15

### Changed
- **Dictionary filters fit in one row.** The ten status buttons, the level buttons and the sorting buttons are replaced by three small drop-downs: *Status* (📌 In progress by default), *Level* and *Sorting*. A drop-down that is not on its default value is highlighted. The part-of-speech filter is gone from the dictionary (it is still in the *Word set* picker for trainings).
- **One line per word**, as in LinguaLeo: the Armenian word, status badge, transcription and translation. Tap a word to see the rest: topic, part of speech and rank, the letters it still needs, progress and the reset button. 🔊 stays on the line. On wide screens the progress dots stay visible on the line too.
- *Progress by level* and *Add your own word* are slimmer.

## [0.6.25] — 2026-12-15

### Changed
- **The Dictionary no longer needs long scrolling.** The word list is split into pages of 30 words with buttons *← 1 2 … 71 →* under it. *Show 30 more* adds the next 30 words to the current page, so the page gets longer and the number of pages goes down (30 → 60 → 90 words per page). Changing a filter, the sort order or the search goes back to page 1 with 30 words.
- **The Dictionary opens on the new filter "📌 In progress"**: words you are learning, tricky words and words due for review. *All* and the other filters are still there.
- **Settings and the account moved to their own screen**, opened by the new ⚙️ button in the top bar (👤 opens it too). Before, they sat under the whole word list.
- *Progress by level* in the Dictionary is now a folded block, so the list starts higher on the screen.

## [0.6.24] — 2026-12-15

### Fixed
- Keyboard trainer, "Find the key": the green box around a correctly found letter no longer cuts off letters that go below the line (ք, ջ, ր, փ …) and is centred on the letter (the trailing letter-spacing used to push it to the right). The letter box has the same size before and after the answer, so the keyboard below does not jump.

## [0.6.23] — 2026-12-11

Fixes found by analysing the practice log of 9–11 December.

### Fixed
- **A word you have already met no longer gets the "new word" card again.** Before, a word that was not fully learned after its first lesson (for example, one mistake in *Build the word*) came back in the next daily lesson with its intro card, as if it were new. Now the intro card is shown only once per word, in the daily lesson, Brainstorm and every other training.
- **Single-exercise trainings and Dictation show the intro card for a word you have never seen**, right before its first task (before, you could be asked to type a word you had never been shown).
- **An accidental tap right after a new card appears is ignored.** In the letter quiz the next card comes up by itself after a right answer, so a second tap could land on the new card and count as a wrong answer (the log had an "answer" after 0.2 s). Taps on answer options and on *Build the word* tiles within 0.35 s of a new card are now ignored.
- **The "≈N min" pace ignores cards that were left without an answer** (the session was closed on them), so they no longer make the pace look faster.

### Changed
- **Session minutes in the log are active minutes.** Word and letter trainings add up the time spent on the cards (each card capped at 1 minute); keyboard trainings use their active typing time. Before, the minutes included pauses, so a 54-second keyboard session could be logged as 2.1 minutes. The pace behind the "≈N min" hints now uses active time too.
- **`xpPerMin` in the log is rounded to one decimal place** in every training (keyboard sessions used to write 12.618276726341909).

### Added
- **The keyboard trainer writes which keys went wrong** into the log: wrong presses per letter (`miss`), the three slowest letters (`slow`), and in the word modes the words typed with mistakes (`wErr`).
- **The exported log carries a `legend`**, a short explanation of every session kind, task code (`wt`, `tw`, `L1`, `W` …) and field.

## [0.6.22] — 2026-12-11

### Fixed
- **Keyboard trainer: the "this key" hint was almost invisible.** When the row was already highlighted, the row style won over the key style, so only the letter on the key changed colour (and in *blind* mode, with no letters, nothing changed at all). Now the hinted key gets a solid orange background. The green/red flash after a press and the selected key in *Explore* also stay visible inside a highlighted row.

### Changed
- **Highlights fill the background instead of recolouring the letter**, so they are easier to see:
  - *Build the word* and the keyboard word modes: placed letters sit on a soft green background, the current slot on a soft orange one (before: only the letter turned green).
  - Keyboard *Find the key*: the found letter gets a green tile (before: green text).

## [0.6.21] — 2026-12-10

### Changed
- **The streak counts a day only when the daily goal is reached.** Some XP is no longer enough: today joins the streak 🔥 at the moment your XP reaches the goal. The result screen says *+1 day today* exactly then.
- **Every day keeps its own goal.** The app now remembers which goal each day had (a new synced field `gd`, one small number per day). If you raise or lower the goal, past days are not re-judged and the streak does not break backwards.
- **Your current streak is kept.** Days from before this version have no stored goal, so they still count under the old rule (any XP).
- Until the goal is reached, the home screen says how much XP is left *to keep your streak*. The 7-day strip shows a flame only on days that count toward the streak; a soft dot means some XP but the goal was not reached.
- *Best streak*, the 30-day chart, the calendar and the 🎯 marks in Statistics use the goal of each day.

### Notes
- A device still on 0.6.20 or older does not store the goal of the day. Days practised only there count under the old rule. Update every device.

## [0.6.20] — 2026-12-10

### Changed
- **The practice log is synced across devices** when you are signed in. It travels in the same cloud document as the progress (a separate `log` field), so it adds no Firestore reads or writes and stays well inside the free plan (60 sessions ≈ 30 KB). The logs of all devices are joined: a session is identified by its start time and type, nothing is overwritten.
- So the export button gives the whole log from any device, and the *≈N min* estimates use your pace from all devices.

### Notes
- A device still on 0.6.19 or older rewrites the cloud document without the log; the log comes back from the other device on its next sync. Update every device to keep it in the cloud.

## [0.6.19] — 2026-12-10

### Fixed
- **Time estimates were 2–3 times too long.** The practice log showed about 13 XP a minute instead of the assumed 4, and about 3–4 s per letter task instead of 20 s per task.
  - *Daily lesson* now counts each task by its own type (letter ≈ 3–4 s, choice ≈ 5–7 s, build ≈ 9 s, typing ≈ 12 s, +15% for retries) and counts only the exercises a new word still needs (it used to count all five every time).
  - The *≈N min* next to the daily goal and the goal options uses your real pace.

### Changed
- **Estimates adapt to you.** Once the practice log has at least 5 answers of a task type, its time is the median of your own answers (pauses over 60 s are cut). XP per minute comes from your last 30 sessions once they add up to 3 minutes. Until then the defaults above are used (10 XP a minute).

## [0.6.18] — 2026-12-09

### Added
- **Practice log export.** Every training now writes a short log on the device: the type of each task, the word or letter, right or wrong, seconds to the first answer and total seconds spent on the task, plus the start and end of the session, the planned number of tasks and the *≈N min* estimate it showed. Keyboard-trainer sessions are logged too (duration, active typing time, letters per minute).
- *Dictionary → Settings → 📋 Export practice log* saves it as `armenian-words-log-<date>.json` (or copies it to the clipboard if saving a file does not work). The file is meant for checking the real pace against the time estimates.

### Notes
- The log stays on this device only (not synced, so it does not use the Firebase quota) and keeps the last 60 sessions.

## [0.6.17] — 2026-12-08

### Added
- **Letter path: learn letters by a plan instead of picking them.** The 39 letters are split into 13 steps of 3 letters. The *Alphabet* tab shows the current step, a *Learn step N* button and the whole route; a step is done once all its letters are learned, and the next one opens on its own (the end screen of a training says so and offers the next step).
- The order is computed from `words.json` (`tools/letter_path.py`): each step adds the letters that unlock the most common words, and look-alike letters (դ/ղ, գ/զ, ո/ս/ռ, հ/ի, պ/փ, չ/ջ) never share a step. After 12 letters about 210 words are open, against about 120 with the plain frequency order.
- Switch *Learn letters by the plan* on the alphabet card (on by default). Turned off, everything works as before: you pick letters yourself.

### Changed
- With the plan on, the *Daily lesson*, the *Handwriting* training, *+ next 5* and the *By plan* sort of the alphabet follow the plan order.

## [0.6.16] — 2026-12-07

### Changed
- **New Pastel palette modelled on apps people like for their look** (Notion, Airbnb, Headspace, Duolingo):
  - calm warm-grey paper background and white cards, soft near-black text (never pure black);
  - one accent colour, Headspace-like orange, used only for buttons, the goal ring and charts;
  - big cards get flat soft tints (pale orange *Daily lesson*), like Notion's highlight colours;
  - the dark theme uses soft greys with off-white text instead of brown tones.

## [0.6.15] — 2026-12-07

### Changed
- **Calmer Pastel colours, easier on the eyes.** The background is a near-neutral warm off-white, buttons and accents are a muted clay colour instead of bright peach, and the big cards (*Daily lesson*, *Brainstorm*) are only lightly tinted instead of filled with bright colour. The dark version uses softer text and quiet tinted cards.

## [0.6.14] — 2026-12-07

### Changed
- **Warmer Pastel colours.** Cream background, peach-coral buttons and accents, apricot *Daily lesson* card, butter-yellow *Brainstorm* tile and warm brown text instead of the cool mint and teal. The dark version is warm too: dark cocoa background with peach accents.

## [0.6.13] — 2026-12-07

### Added
- **Theme switch.** A 🌗 / ☀️ / 🌙 button in the header cycles *System → Light → Dark*. The same choice is in *Dictionary → Settings → Theme*. *System* follows the device as before.
- **Colour schemes** in *Dictionary → Settings → Colours*: **Pastel** (new, default) and **Classic** (the old orange look).
- **Pastel** uses peach, mint-teal and soft pink (#FAE3D9, #BBDED6, #61C0BF, #FFB6B9) and has its own light and dark versions. The Daily lesson card is mint, the Brainstorm tile is pink.

### Changed
- The app title and its subtitle no longer squeeze into the header buttons on narrow phones.

### Notes
- New synced settings `look` (auto / light / dark) and `pal` (pastel / classic).

## [0.6.12] — 2026-12-07

### Changed
- **Friendlier Statistics screen.** Summary numbers are now four tiles with icons. The XP chart shows the 30-day total in large type, *≈XP a day* and *goal: N of 30* badges, rounded bars and a softer goal line.
- **Compact practice calendar:** small rounded squares that no longer stretch on wide screens, 18 weeks, colours that read well in the dark theme too; the legend shows XP (0 … twice the goal).
- **Tap a bar or a calendar day** to see its date and XP under the chart (🎯 when the goal was met).

## [0.6.11] — 2026-12-07

### Added
- **Statistics screen.** Open it from the home screen: *Progress* → 📊 *Statistics* (the row also shows XP of the last 7 days).
  - Summary: current streak, best streak, days practised, total XP.
  - **XP in 30 days:** a bar chart with the daily-goal line, the total, the average per day and how often the goal was met.
  - **Practice calendar** for the last 17 weeks: the darker the square, the more XP that day (goal met / twice the goal).
  - **Words with mistakes:** top 10 words with the most mistakes of all time. Tap a word to open its card.
- **Training "Words with mistakes"** from the Statistics screen: up to 10 words with the most mistakes (from the current word set and learned letters), two different exercises each.

### Notes
- No new data: the screen uses the XP history and the mistake counter each word already had, so it works on old progress right away.
- Calendar colours are based on the current daily goal, since goals of past days are not stored.

## [0.6.10] — 2026-12-06

### Added
- **Pictures for words.** About 340 concrete words now have an emoji picture: 🐈 կատու, 🍎 խնձոր, 🚌 ավտոբուս, 👂 ականջ, 🌧️ անձրև, colours 🔴 🟢 🔵 and so on. A picture next to the word helps to remember it. Abstract words have no picture on purpose.
- The picture is on the new-word card, next to the translation when the translation is the question (Translation → word, Builder, Writing, Keyboard "Type the translation") and in the dictionary list. When the Armenian word is the question (Word → translation, Reading, Dictation), it appears only after you answer.
- **Setting "Word pictures: On / Off"** in Dictionary → Settings.

### Notes
- New optional field `emo` in `words.json`; the built-in word list got an optional 5th column with the picture.

## [0.6.9] — 2026-12-06

### Changed
- **Smart spaced repetition (FSRS).** Review no longer moves every word along the same 1-3-7-14-30-60-120 day ladder. Each word now has its own stability and difficulty, and the next review is planned for when you would still remember it with a 90 % chance. Easy words go away for weeks and months quickly, words you keep missing come back often. A forgotten word comes back in a day or two instead of only one step down.
- **The app grades each word itself**, no extra buttons: a mistake = *forgot*, a hint or a slow answer (over 20 s) = *hard*, a fast typed answer (Writing, Builder, Dictation under 12 s) with quick choice answers = *easy*, otherwise *good*. This works in Review, in the review part of the Daily lesson and in "Type the translation" of the Keyboard trainer.
- A newly learned word now comes back in about 3 days (about 1 day if it had mistakes while learning), not always the next day.
- The review level badge ("lvl 1–7") and the *Mastered* status now follow the word's stability (mastered = 21+ days).

### Notes
- Nothing is lost: words learned earlier keep their current due dates and get FSRS values from their old level on the first review.
- New synced fields per word: `stb`, `dif`, `rv`, `lap`. Older app versions on other devices keep working; with two devices the more recent review wins.

## [0.6.8] — 2026-12-06

### Added
- **Numbers in 6 word sets, from easy to hard.** The old single *Numbers* topic is split into *Numbers 1: 0–10* → *Numbers 2: 11–20* → *Numbers 3: tens* (30–90 and 100) → *Numbers 4: big & parts* (thousand, million, billion, half, one and a half, quarter) → *Numbers 5: compound* (21, 25, 35, 99, 200, 500, 2000) → *Numbers 6: ordinals* (first … tenth). Pick any of them in *Word set ▾*.
- 25 new words: zero, 13, 16–19, the tens 30–90, billion, the compound numbers and the ordinals 7th–10th. Number words that were already in the frequency dictionary (11, 12, 14, 15, 20, million, ¼, 1½, first … sixth) moved from *Other words* into the number sets.

### Changed
- Number translations now show the digit: "four (4)", "fifth (5th)", "half (½)".
- A saved word set that had the old *Numbers* topic now selects all six number sets.

## [0.6.7] — 2026-12-06

### Changed
- **Word set filters in one button**, like "All words" in Lingualeo. Topics, level and part of speech no longer take half of the home screen: right above the exercise tiles there is one *Word set ▾* button with a short summary ("all words", "Family · Top 500", "3 topics · Verbs") and the number of words in the set. A tap opens a bottom sheet with the same chips, a *Reset* link and a *Done · N words* button. The sheet closes with *Done*, a tap outside or Esc. The button is highlighted when the set is narrowed by any filter.

## [0.6.6] — 2026-12-06

### Added
- **"My mistakes" card on the home screen**, right under the Daily lesson (like the mistakes collection in Duolingo). A red counter shows how many *Struggling* words there are, the first few words are listed, and a tap starts the 💪 Tricky words training. The card appears only when there are such words. Words hidden by the current word set filters are mentioned in a small line ("3 more outside the chosen word set").

### Changed
- The small "Struggling: N → Practice" line under the home stats is replaced by the new card.

## [0.6.5] — 2026-12-05

### Fixed
- **Letter questions no longer repeat forever.** In the letter quiz, handwriting and the letter part of the daily lesson a missed question used to go to the end of the queue again and again. Now letters follow the same rule as words: a missed question comes back 3 tasks later; 2 mistakes on the same question remove it; 3 mistakes on one letter set the letter aside until the next session ("Let's set this letter aside until next time"). The result screen shows how many letters were set aside. Nothing is saved for a set-aside letter: its mistakes already lowered its mastery.

## [0.6.4] — 2026-12-05

### Added
- **Daily goal presets:** Easy 10 XP, Regular 20, Serious 30, Intense 50, each with about how many minutes a day it takes. They replace the number field in Settings.
- **"How much do you want to practise a day?"** card on top of the home screen for a new user. It disappears after a choice. It is a card, not a pop-up, so on a new device cloud sync can still bring your old goal in.
- **Tap the goal ring** on the home screen to change the goal.

### Changed
- People who already practised keep their current goal and are not asked. A goal that is not one of the presets (for example 25 XP) keeps working until you pick a preset.
- New synced setting `goalSet` (was the goal chosen).

## [0.6.3] — 2026-12-05

### Changed
- **New home screen order:** today's goal and streak → 🎯 Daily lesson → exercise tiles. The tiles are now right under the lesson instead of at the very bottom.
- **One main button.** The Daily lesson is the only big coloured call to action; ⚡ Brainstorm is now a regular tile like the others.
- **Compact progress block.** "Alphabet learned" and "Frequency dictionary" are one line with a bar each (letters learned and words available; the first frequency level not finished yet). Tap a line to open the full card.
- The full "Alphabet learned" card (next letters to learn, "Only words made of learned letters" switch) moved to the top of the **Alphabet** tab; the full frequency card moved to the top of the **Dictionary** tab. While no letters are learned yet, the alphabet card still sits on top of the home screen as the first step.
- Topics, level and part-of-speech filters are grouped under a new **Word set** heading below the tiles.

## [0.6.2] — 2026-12-05

### Fixed
- **Number keys 1–9 now pick an answer in every multiple-choice exercise even when the Armenian keyboard layout is on** (Reading, Word → translation, Translation → word, letter quiz). In the Armenian layout the top row types letters (1 = է, 2 = թ …), so the key was read as a letter and ignored. The app now looks at which key was pressed, not which character it typed. The number pad works too.

## [0.6.1] — 2026-12-05

### Added
- **Today's goal ring and day streak on the home screen.** The top card now shows a ring that fills as you earn XP toward the daily goal, a big 🔥 streak counter ("4 days in a row") and a strip of the last 7 days (goal met = 🔥, some XP = soft dot, nothing = empty, today = dashed). Under the streak: how much is left ("18 XP to go — about 5 min"), "Practise today to keep your streak" when today has no XP yet, or "Goal done" when it's reached. The ring grows smoothly when you come back from a training.
- **Goal and streak on the result screens** (all trainings and the Keyboard trainer): the goal bar grows from where it was to the new value, "🎉 Today's goal is done!" when this session crossed it, and "+1 day today" when the session started today's streak day.

### Changed
- The small 🔥 pill in the home top bar is replaced by the new card.
- The streak rule is unchanged: a day counts when it has any XP.

## [0.6.0] — 2026-12-02

### Added
- **⌨️ Keyboard trainer** — a new tab that teaches where Armenian letters are on the keyboard: Explore, Find the key, Blind find, Type the word, Type the translation. Sessions of 10 / 20 / 40, result screen with accuracy, letters per minute and the 3 weakest letters; stats card with a heat map of the keyboard.
- Works with a physical keyboard through `KeyboardEvent.code`, so the Armenian layout does not need to be installed; fully usable by touch on phones (no system keyboard).
- `keyboards.json`: Armenian Phonetic (Windows) layout generated from Unicode CLDR (release-42) by `tools/cldr2json.py`. The format allows more layouts; a layout selector appears when there is more than one.
- Letters you miss or find slowly come up more often. After 2 mistakes the row is highlighted, after 3 the key.
- "Type the translation" counts as a word repetition (a due word gets the Review step; a word that is not learned yet counts as the Writing exercise).
- New progress fields `S.kb` (per-letter stats), `S.kbSet`, `S.kbBest`. Written once per session, synced letter by letter. Old exports import with `S.kb` empty.

### Changed
- The Review step (level up / down) is now one shared function `reviewStep()`, used by Review, the daily lesson and the Keyboard trainer.
- Roadmap: "emoji for words" moved from 0.6.0 to 0.7.0.

## [0.5.11] — 2026-11-26

### Added
- **Letter mastery fill on the alphabet cards.** Every letter has a score from 0 to 100 %, separately for print and handwritten; the card fills from the bottom up. Points come from the letter quiz, handwriting and all word exercises; mistakes on a specific letter lower it. Max +25 per letter per mode per day; repeating the same word in a session gives half, then nothing. See "Letter mastery" in the README. All numbers are in the `MASTERY` object.
- "Rust": a letter not practised for 7 days turns grey-olive (keeps its %). 100 % = fully filled card with a glow. The fill grows smoothly when you come back to the Alphabet tab.
- Tap a letter in the Alphabet tab to see "Mastery: 64% · practised 3 days ago". Legend under the grid, `aria-label` with the percentage on every card.
- **💪 Train weak letters** button: opens the letter list with the 5 weakest learned letters preselected (rusty ones first). Shown when 2+ letters are learned.

### Changed
- "✓ I know the selected" raises the letter's score to 30 %, "✗ Forgot the selected" resets it to 0.
- Cloud sync is written once at the end of a training (or when you leave it), not after every answer.

### Migration
- New progress field `S.lm`. Already learned letters get a starting score from their answer history (at least 30 %); old exports import without errors. Update the app on every device so the fill syncs.

## [0.5.10] — 2026-11-25

### Fixed
- **Words with unlearned letters no longer appear in trainings.** With "Only words made of learned letters" on:
  - *Translation → word*: the wrong answer options used to be taken from the whole dictionary when fewer than 10 words were available, so they could contain letters you had not learned. Now only words made of learned letters are shown, even if that means fewer options.
  - *Builder*: the extra (wrong) letter tiles used to be topped up with unlearned letters when there were not enough learned ones. Now only learned letters are used, even if there are fewer extra tiles.
  - *Review* (and the review part of the daily lesson): a word that contains a letter marked as forgotten waits until that letter is learned again.

### Added
- 27 short common words in `words.json` (e.g. են, ալո, վայ, տետր, տոմս, կանոն, նավակ, կիտրոն, սալոր, ելակ, մետրո, լար, սանր, թել, հարս). They are marked `"extra": true` and have no frequency rank, so the "Top N" filter does not show them.

## [0.5.9] — 2026-11-22

### Added
- **Word statuses** (a 0.7.0 roadmap task, done early): New, Learning, Struggling, Due, Learned, Mastered. Coloured badge on every word in the dictionary and on the summary screen, plus a status filter in the dictionary.
- **Mistake limit in a session.** A missed task comes back 3 tasks later instead of right away; 2 mistakes on one task remove the task; 3 mistakes on one word set the word aside as *Struggling*. Already passed exercises are kept. A word that fails in Review goes back to level 1, due tomorrow.
- **💪 Tricky words** training and a "Struggling: N → Practice" line on the home screen. Struggling words also come back in Brainstorm / the daily lesson (max 2) and in single-exercise trainings (max 30%). Two mistake-free sessions in a row clear the status.
- Summary screen: "Set aside: N" with the words; tap one to open a calm word card (translation, transcription, letters, audio). If every word was set aside, a gentle "These words are stubborn today" message.
- Brainstorm and the daily lesson skip the exercises a word has already passed.

### Changed
- Builder: the first wrong letter is only highlighted; the second one fails the attempt (was: up to 3 mistakes, and any mistake made the answer wrong).
- A correct answer on a retry gives half XP.
- The progress bar shrinks when tasks are removed, so it no longer gets stuck.

### Fixed
- README.md was accidentally emptied in 0.5.8; it is restored.

## [0.5.8] — 2026-11-22

### Added
- **Sync details.** "👤 Account & sync" → "Details" shows the app version, the account, what is on this device and what was in the cloud (words, learned words, letters, XP), when the cloud copy was saved and by which version, and the exact error if there is one. Helps to see where sync stops.

### Fixed
- The service worker now always asks the server whether a file has changed, so a phone no longer keeps an old version of the app for up to 10 minutes after an update.

## [0.5.7] — 2026-11-22

### Fixed
- **Learned letters now sync.** They used to travel as one list, so when both devices already had progress from before sync, one device's list could win and the letters learned on the other did not show up. Now every learned letter (printed and handwritten) is synced on its own, like words: letters learned on different devices are combined, and a letter you un-learn is removed everywhere.

## [0.5.6] — 2026-11-22

### Added
- **Cloud sync with Google sign-in** (a 0.8.0 roadmap task, done early). New "👤 Account & sync" section (the 👤 button at the top opens it): sign in with Google and the same progress is on your phone, computer and any browser. Signing in is optional — without it everything works as before, offline, in localStorage.
- Profile: Google photo, name and email, sync status ("Synced · 15:32", "Offline — will sync later"), "Sync now" and "Sign out". Signing out keeps the progress on the device.
- Progress is stored in Firebase (project `barev-c3b95`, free Spark plan) as one Firestore document `users/{uid}`. Access rules are in `firestore.rules`: each user can read and write only their own document.
- **Safe merging.** Every change is stamped with its time (per word, per letter, per day of XP, per own word, per setting). When two devices meet, the newer change wins piece by piece, XP of the same day takes the larger number, and deletions (reset word, reset all, delete own word) spread too. So practising offline on two devices loses nothing.
- Changes are sent a few seconds after the last answer, when you leave the app, and when the internet comes back; changes from other devices are fetched when you open or return to the app. Nothing is swapped in the middle of a lesson.
- The Firebase code is downloaded only after you have signed in once, so the app stays light for everyone else.

## [0.5.5] — 2026-11-22

### Added
- **PWA: install and offline.** `manifest.json` (name, icons 192/512, `display: standalone`, theme colour) and `service-worker.js`. Open the app once, and after that it works without internet; on a phone it can be added to the home screen as an app.
- The service worker downloads files from the network first (so you always get the newest version and words.json) and uses the saved copy when offline. The cache name includes the app version, so every new `APP_VERSION` refreshes the cache and removes the old one.
- App icons and a favicon.

## [0.5.4] — 2026-11-22

### Added
- **Enter with no answer = "I don't know"** in every word exercise and in the Letters quiz: the correct answer is shown, it counts as a mistake, and the word comes back later in the session. `Shift+Enter` still works everywhere. In Writing and Dictation, Enter still checks the answer when something is typed.
- An "I don't know" button under the choice exercises and the Builder (handy on a phone, where there is no Enter key).

## [0.5.3] — 2026-11-22

### Added
- **2000-word frequency dictionary.** Words now load from `words.json` (2000 most frequent words, ranked by the UD Armenian-ArmTDP corpus + OpenSubtitles). It is merged with the old built-in list: shared words take the translation and transcription from `words.json` and keep their topic; the 68 old-only words (lavash, khorovats, barev…) stay; the 1736 new words go to the new topic "Other words". 2068 words in total.
- **New words in frequency order** (the most common words first). Settings → "Order of new words": By frequency (default) / By topic.
- **Filters: level and part of speech** — on the home screen (they apply to all exercises) and in the dictionary. Level: Top 500 / 1000 / 1500 / 2000 / All. Part of speech: nouns, verbs, adjectives, adverbs, pronouns, function words.
- Dictionary: part of speech and rank on every word ("verb · #12"), sort by frequency / A–Z / topic, a "🔓 Available" filter (words made of learned letters), the list shows 100 words at a time with "Show more".
- Home screen: "Frequency dictionary" card with progress for Top 500 / 1000 / 1500 / 2000.

### Changed
- Wrong answer options now prefer the same part of speech (a verb gets verbs as distractors).
- The "Learn next" letters are counted within the current filters.
- Faster on phones: the lists of available words are computed once and reused.
- If `words.json` cannot be loaded (for example, `index.html` opened directly from disk), the app shows how to start a local server.

## [0.5.2] — 2026-11-22

### Added
- **Letters quiz setup screen.** The 🔤 Letters card on the home screen no longer starts the quiz right away: it first shows all 39 letters (by frequency, learned ones marked ✓) where you tap to add or remove letters, plus "+ next 5" and "Select none". The Start button shows how many letters are in the quiz.
- **"Learn next" letters are clickable.** On the home screen, tapping a suggested letter adds it to the quiz selection (tap again to remove); a "Train selected" button opens the setup screen.

## [0.5.1] — 2026-11-22

### Added
- **🎯 Daily lesson** — one button on the home screen that builds a 10–15 minute session for today: words due for review, the 3 letters that unlock the most words, and 3–5 new words through every exercise. The card shows what is inside and an estimated time, and turns grey with "Done today" once finished.
- Versioning: `APP_VERSION` in `index.html`, version label on the home screen, this changelog and a roadmap to 1.0.0 in the README.

## [0.5.0] — 2026-11-22

Baseline: everything built before versioning was introduced.

- Exercises: Brainstorm, Word → translation, Translation → word, Reading, Builder (tap or type, Armenian layout or by sound), Writing, Dictation, Handwriting, Letters, Review (1-3-7-14-30-60-120 days).
- Alphabet first: 39 letters sorted by frequency, print and handwritten modes; word exercises use only words made of learned letters.
- ~330 words in 15 topics with Russian and English translations, own words, transcription in Cyrillic or Latin.
- XP, daily goal, day streak, hotkeys, export / import of progress, RU / EN interface.
