# WeHa 07 Boyoz — To Do

Work through these in order. Check off items as they're completed.

_Last checked against the code: 2026-12-24._

The prioritized plan from the Dec 23 site review (fixes, league features from the sheet, design) is in [PROJECT_PLAN.md](PROJECT_PLAN.md).

---

## ✅ Done

- [x] Full visual redesign of index.html — basketball theme, dark mode
- [x] All 10 player colors and design tokens
- [x] Nav with hamburger mobile menu
- [x] Basketball court grid pattern in hero
- [x] "The League" section with all 10 player cards
- [x] Quiz redesigned — stacked buttons, progress indicator, animated result
- [x] Spin wheel built as real SVG pie chart, with all 10 players
- [x] Hall of Champions restored and redesigned as season cards
- [x] Wingmasters table properly styled
- [x] Firebase debug banner removed
- [x] Mobile-responsive breakpoints throughout
- [x] Light mode (default) with theme toggle persisted via localStorage
- [x] Full league history 2014–2026 (13 seasons) in HISTORY array
- [x] players.json with full real name ↔ nickname mapping
- [x] "A-Train" display name fixed
- [x] Player avatars added for all 10 players
- [x] League Rules moved to rules.html
- [x] Rules page checked against the league sheet (Dec 23): coin flip tie-breaker,
      draft weekend room picks, payouts in dollars, lottery spots 5-6 wording,
      "Last updated" date. Keeper "Round 3 or later" wording confirmed by Matt
- [x] Games hub (games.html), with quiz and wheel on their own pages
- [x] Simplified global nav, Starting 5 Jollies added to Games
- [x] PROJECT_BRIEF.md written
- [x] Roc gets Toilet Bowl Champ + Ringless badges (cards can show several), and replaces Nee in Hall of Wingmasters 2026
- [x] Guess Who rebuilt in play.html: a room code game anyone can start
      (no admin page needed) and a Daily Challenge with a shareable,
      Wordle-style score. Both have Easy (pick from 4 names) and Hard (type
      the name, partial points). Uses the photos already saved in Firebase
- [x] Guess Who names checked against the printed yearbook names (Dec 22):
      guesswho-names.json fixes 116 of 339 (yearbook names shown, short
      first names still count, 2 wrong photos left out). Secret nicknames
      from Matt's list (Mitt, Shmoo, Roc, Beans...) score double in Hard
      mode. Edit the `secret` lists in guesswho-names.json to change them
- [x] Guess Who: players pick their name from the 10 nicknames or Guest (no
      typed names). New All-time Hard scores list (average percent and days
      played; guests not counted; first score each day counts). A phone's
      earlier Hard daily scores count once it picks a name (Dec 23)
- [x] Guess Who: Seeley, Bennett and Nick (friends who play but aren't in
      the league) can pick their own names, between the league names and
      Guest. Their Hard scores count on the all-time list. They're only in
      play.html (the FRIENDS list), not players.json, so the rest of the
      site stays league-only (Dec 24)
- [x] Guess Who all-time list shows points beside the percent ("27/30 · 90%",
      Scott's ask), and only players with 3 or more days played are ranked.
      Players with fewer days are listed below the ranked list. Change
      ALLTIME_MIN_DAYS in play.html to change the minimum (Dec 24)
- [x] Link previews: every page has a description, a preview image
      (images/og-image.png, basketball + league name, no photos or names)
      and a basketball icon (favicon.svg, favicon.ico, apple-touch-icon.png).
      PROJECT_PLAN 1.9 (Dec 23)
- [x] Titles leaderboard at the top of Hall of Champions: titles, finals
      trips and runner-up finishes per manager, worked out from HISTORY
      (updates itself when a season is added). PROJECT_PLAN 2.5 (Dec 23)
- [x] Guess Who: a last name that's spelled further off but sounds right
      (same first letter, at most 3 letters off) is "close". Alone it scores
      like a first name; with the right first name it scores like a last name.
      Same top score and share text. Tested against all 337 saved names.
      PROJECT_PLAN 1.11 (Dec 23)

- [x] Search: Guess Who (play.html) has a noindex tag, and robots.txt keeps
      the yearbook pages (images/pages/) and guesswho-names.json out of
      Google, Google Images included. play.html is left out of robots.txt on
      purpose so Google can read its noindex. Homepage title and description
      reworded, and games.html no longer says "yearbook" (Dec 24)

- [x] Google Search Console set up under Matt's Google account and verified
      with a tag in index.html (keep that tag, or verification is lost).
      Temporary removals requested for play.html, images/pages/ and
      guesswho-names.json; they last about six months, and the noindex and
      robots.txt keep them out after that (Dec 24)

---

## 🔥 Immediate

- [ ] Guess Who sign-in (Dec 24): play.html now asks for Google sign-in and the
      group's invite code; the organizer page lists members, changes the code and
      copies the photos into Firebase. Matt: do the Firebase steps in
      GUESS_WHO_LOGIN.md (turn on Google sign-in, add the site, add yourself to
      gwadmins, merge, paste firestore.rules, make the code, copy the photos)
- [ ] After the photo copy is checked: remove images/pages/ and
      guesswho-names.json from the site, and the page fallback in play.html
- [ ] Decide whether to clear the yearbook pages from the repo's public history
- [ ] admin.html stops working once firestore.rules is published (it isn't needed)
- [ ] Decide whether to reword "Bad at yearbook game" in the Wingmasters
      table (index.html), the last place the homepage says "yearbook game"
- [ ] Full visual QA on mobile and desktop
- [x] Guess Who: Daily Challenge scores now save. Sam added Matt to Firebase
      and Matt added a `scores` rule under `rooms/{roomId}` (Dec 22)
- [ ] Guess Who: test the room code game and Daily Challenge on the live
      site with real phones. If starting a game fails, Sam needs to
      allow writes to the `rooms` collection in Firebase (Firestore rules)
- [ ] Guess Who: some photo crops show yearbook quotes or the page edge.
      Check r250 (scan cuts off the name; saved as Brittany Ross for now)

---

## 🎨 Design Polish

- [ ] quiz.html: update questions to cover all 10 players (only Dmac, Shmoo
      and Mittsy are possible results today)
- [ ] quiz.html: player-specific hover colors on answer buttons (all orange today)
- [ ] Review and sign off on mobile layout on a real phone

---

## 📄 Other Pages

- [ ] play.html — finish the redesign (has the shared nav; page body still uses
      the old blue palette). Design critique first
- [ ] admin.html — apply new design system
- [x] starting5jollies.html — playable now: tap one pick per column for $15 or
      less, see your lineup, share it as text. Shared nav, light and dark
      themes, phone layout stacks the columns (Dec 23)
- [ ] Standardize Firebase SDK on 10.12.4 (index.html and play.html are on it;
      admin.html is still on 12.3.0)
- [ ] admin.html is no longer needed to run Guess Who. Decide with Sam
      whether to delete it
- [x] games.html: Guess Who card blurb mentions the Daily Challenge (Dec 22)

---

## 📊 ESPN Data Integration

- [ ] TIER 1: Get missing team names from Sam or ESPN history and add to
      HISTORY (champions 2016–2020, runners-up 2014–2020)
- [ ] TIER 1: Update index.html to read player data from players.json
      instead of hardcoded PLAYERS array
- [x] TIER 2: Write Python fetch script (scripts/fetch_espn.py) using
      cwendt94/espn-api — outputs league-data.json with full season history.
      Not yet run against ESPN (needs Matt's league ID and cookies)
- [ ] TIER 2: Matt runs scripts/fetch_espn.py once, checks league-data.json,
      then fills missing team names in HISTORY
- [ ] TIER 2: Update index.html to read HISTORY from league-data.json
- [x] TIER 2: Document how to get ESPN_S2 and SWID cookies and run the
      fetch script (scripts/ESPN_DATA.md). Never commit the cookie values
      (.env is in .gitignore)
- [ ] TIER 3: GitHub Action to auto-run fetch script and commit updated
      league-data.json on a schedule

---

## ✨ New Features (future)

- [ ] Regular season winner per year (separate from playoff champion)
- [ ] Season-by-season team name history — tooltip or dedicated page
- [ ] Current season standings / live leaderboard on homepage
- [ ] Player profile pages — stats, titles, team name history, photo
- [x] Hall of Wingmasters 2026 row filled in for Roc (Matt's words, Dec 22)
- [ ] Hall of Wingmasters — confirm the earlier rows with the group
- [ ] Season recap / news section for trash talk and highlights

---

## ⚙️ Project Hygiene

- [ ] Finish setting up Claude Project in Cowork with PROJECT_BRIEF.md
- [ ] Keep TODO.md and PROJECT_BRIEF.md updated each session
- [ ] Confirm Nee and Streim are correctly mapped (ask Sam to verify)
- [x] Confirm who "Gunner" is: Gunner is Dmac (Matt confirmed Dec 22)
- [ ] Update CLAUDE.md player table (avatar column is out of date)

- [ ] Easy mode is hidden for now in the Daily Challenge and the room code game
      (Matt, Dec 22: "a little too easy"). To bring it back, set DAILY_EASY_ON
      and ROOM_EASY_ON to true in play.html.
- [ ] Guess Who Hard: decide how to give partial credit for a close last name
      (2 letters off scores nothing today). See PROJECT_PLAN.md 1.11
