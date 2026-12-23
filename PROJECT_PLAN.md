# WeHa 07 Boyoz — Project Plan

_Written 2026-12-23 after a review of the live site (light and dark, phone and
desktop widths), the code, and the league's Google Sheet. Pick items up in
order. Size: **S** = an hour or two, **M** = an evening, **L** = a few sessions._

Items marked **🔒 Needs Matt's OK** would put real names, personal details,
jokes about members, or league data from the sheet on the public site (this
repo is public). Ask before building them.

The site's project rules still apply: no frameworks or build step,
mobile-first, 44px touch targets, no sideways scrolling, check light and dark,
and don't redesign play.html or admin.html until index.html is approved.

---

## 1. Fixes (do first)

| # | What | Why it matters | Size |
|---|------|----------------|------|
| 1.1 | ✅ **Done Dec 23. Keeper wording "Round 3 or later" confirmed by Matt.** **Rules page: match the sheet.** The sheet has rules the site is missing: the 4th tie-breaker (coin flip), the rule for trading a pick you don't have (next best pick, can negotiate), how rooms are picked for draft weekend (champion first, regular season winner second, rest from a hat), and the payout in dollars, not only percent. Also confirm "Players can be kept in Round 3 **or later**" (the sheet just says "in round 3"). Add a "Last updated" date. | The rules page is the one people will check in an argument. It should say exactly what the sheet says. | S |
| 1.2 | **"Est. 2017" in the homepage header.** The Hall of Champions starts in 2014 and the sheet's drafts and trades go back to 2013–14. 2017 may be the first keeper year. Pick one and say it. | Easy to spot, easy to fix. | S |
| 1.3 | **Starting 5 page tells visitors it's unfinished** ("this is the clean grid skeleton") and nothing on it can be tapped, while the Games page promises "Pick your squad, defend your choices." Either hide it from Games for now or build it (see 2.8). | Feels broken to anyone who taps it. | S to hide |
| 1.4 | **Games page copy:** subtitle says "Three ways to embarrass yourself" but there are four games. The quiz card says "Answer 3 questions" (fine for now; the quiz rewrite to cover all 10 players is a separate, paused item in TODO.md). | Small polish. | S |
| 1.5 | **Touch targets under 44px:** the Roster / Champions / Wingmasters jump links on the homepage are 34px tall, and so are the desktop nav pills. | Breaks the site's own 44px rule; fiddly on a phone. | S |
| 1.6 | **Wingmasters table on phones** scrolls sideways inside its card with no hint that there's more. Show each row as a small stacked card on narrow screens. | Most visitors are on phones and never see the last columns. | S–M |
| 1.7 | **Rule cards can't be opened with a keyboard or screen reader** (they're plain boxes with a click handler). Use real buttons or `<details>`. | Basic accessibility; no visual change. | S |
| 1.8 | **Badges are typed by hand** (Champion, Ringless). Work them out from the Hall of Champions list instead. | Next season, adding the new champion updates every card by itself. | S |
| 1.9 | ✅ Done Dec 23. **Link previews and icon.** No page has a description, a preview image or a favicon, so a text with the link shows a bare URL. Add a site description, a logo-style preview image (no member photos) and a basketball favicon. | The site gets shared in the group chat; a good preview makes people tap. | S |
| 1.10 | **Season labels.** The Hall of Champions says "2026" for the season that ended in 2026, while the sheet calls the current season "26/27". Consider "2025–26" style labels everywhere. Ask the group which they prefer. | Avoids "wait, which season?" | S |
| 1.11 | ✅ Done Dec 23 (a close last name that sounds right earns partial points). **Guess Who Hard: partial credit for a close last name.** Today a last name of 4 to 7 letters allows only 1 typo, so a 6-letter last name typed with 2 letters off (sounds right, spelled wrong) scores nothing for it. A player suggested scoring by the share of correct letters, or a threshold of correct letters. Options: allow 2 typos from 5 letters up; or add a "close" grade (for example, 70%+ of letters matching) worth less than an exact last name; or match by sound as well as spelling. Pick one, then test it against the saved names so wrong guesses don't start counting. | Last names are the hard part, and near misses feel unfair. Feedback from the group, Dec 22. | S–M |

Already in TODO.md and still open: real-phone test of Guess Who, photo crop
fixes, Firebase SDK version on admin.html, deciding whether to delete
admin.html.

---

## 2. League features from the sheet

The sheet has 35 tabs: rules, lottery odds, dues, keepers, a trade log back to
2013, punishments, draft boards for 2014–2026, each manager's draft history,
and yearly player pools. It does **not** have team names or regular season
winners, so those still need to come from Sam or ESPN (see TODO.md).

Data approach for all of these: keep the sheet as the source. Once a season,
export the needed tabs to a JSON file in the repo (by hand or with a small
script). The pages read the JSON. No build step needed. Because the repo is
public, decide per feature what's OK to publish.

The sheet uses first names (and a few old names like "Collective", "Dzip",
"Nick" in early drafts). A small first-name → nickname map is needed so the
site keeps showing nicknames. **🔒 Needs Matt's OK** for that map and for the
old names.

| # | Feature | What it would show | Size |
|---|---------|--------------------|------|
| 2.1 | **"This Season" box on the homepage** | Defending champ, draft date countdown (two Saturdays before the NBA season), draft lottery odds by slot, toilet bowl result. Optional dues tracker (paid / not paid) — **🔒 Needs Matt's OK**, it's about members' money. | M |
| 2.2 | **Draft history page** 🔒 | Every draft board by year, filter by manager, each year's first round at a glance, "who took this player" search. | M–L |
| 2.3 | **Keeper tracker** 🔒 | Current keepers with years kept, highlighting players in their final allowed year. The sheet's keeper tab lists players but not which team keeps them, so that column needs adding to the sheet first. | M |
| 2.4 | **Trade log** 🔒 | 13 years of trades, filter by manager and year. The tab uses merged cells, so it needs a one-time cleanup before export. | L |
| 2.5 | ✅ Done Dec 23. **Titles leaderboard** | Titles, finals trips and runner-up finishes per manager, worked out from the Hall of Champions data already on the site. No new data needed. | S |
| 2.6 | **Punishment page** 🔒 | This season's punishment, past punishments, and the list of ideas the league votes on. Involves jokes about members. | S–M |
| 2.7 | **Lottery simulator** | A "run the lottery" button using the same odds as the rules, for fun before the real draw (the real one stays on the outside site). | M |
| 2.8 | **Finish Starting 5** | Make the grid tappable: pick five within $15, show your lineup, share it as text like the Guess Who daily score. Content on that page is the group's own; review it with Matt first. | M |
| 2.9 | **Player profile pages** (already in TODO) | Tap a manager card to see titles, finals, team names, Wingmaster years, and (if OK'd) draft history and keepers. Best done after 2.2–2.5 exist. 🔒 for anything beyond what the homepage shows today. | L |

Already in TODO.md: team names by year, regular season winner per year,
standings, ESPN data script, season recap section.

---

## 3. Design

| # | What | Why | Size |
|---|------|-----|------|
| 3.1 | **Shorter homepage header.** On a desktop the header fills the whole first screen; on a phone, half of it, with no league info. Shrink it and put the "This Season" box (2.1) right under it. | The first thing people see should be league news, not empty space. | M |
| 3.2 | **Compact Hall of Champions.** 13 full-width cards make a very long scroll on a phone. Use a 2-column grid or a compact list with the last 5 seasons shown and a "Show older seasons" button. Pair it with the titles leaderboard (2.5). | Faster to scan, less scrolling. | S–M |
| 3.3 | **Manager cards should do something when tapped.** Today they're not links. Short term: tap shows that manager's titles and finals. Long term: profile pages (2.9). | Cards look tappable; tapping and getting nothing feels broken. | S → L |
| 3.4 | **Games page gap.** On a phone there's a big empty band between the header and the first game card. Tighten it. | Gets people to the games faster. | S |
| 3.5 | **Light theme hover colors.** Some hover effects (jump links, nav) still use the dark theme's orange glow on the red-and-wood light theme. Use the theme's own accent. | Polish; light is the default theme. | S |
| 3.6 | **Same look on every page.** starting5jollies.html has its own old look (no shared nav, no light theme); play.html's body still uses the old blue palette. Already in TODO.md; play.html and admin.html wait until index.html is approved. | Feels like one site. | M each |

---

## Suggested order

1. Fixes 1.1–1.9 in one or two small batches (index.html, rules.html, games.html).
2. Design 3.1, 3.2 and feature 2.5 together (homepage pass), then get Matt's sign-off on index.html.
3. Decide with Matt which sheet data can be public, then 2.1 and 2.2.
4. Everything else as interest allows.
