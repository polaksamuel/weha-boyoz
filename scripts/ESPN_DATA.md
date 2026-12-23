# Pulling league history from ESPN

`scripts/fetch_espn.py` reads the league's past seasons from ESPN and saves
them to `league-data.json`: team names, records, points, regular season
finish, final finish, and the champion, runner-up and regular season winner
for each year. It does not save real names, ESPN ids, rosters or trades.

ESPN has no official API for this. The script uses the same hidden one that
sites like Basketball Monster use, through the
[espn-api](https://github.com/cwendt94/espn-api) Python package. ESPN can
change it without notice, so if it stops working, check that package for an
update first.

## What you need

- Python 3 and the package: `python3 -m pip install espn_api`
- Your league ID: open the league on espn.com and look at the address bar.
  It's the number after `leagueId=`.
- If the league is private (the usual case), two cookies from an ESPN
  account that's in the league: `espn_s2` and `SWID`. These work like a saved
  login, so treat them like a password.

## Getting the cookies (Chrome on a computer)

1. Sign in to ESPN Fantasy and open the league.
2. Right-click the page, choose **Inspect**, then open the **Application** tab.
3. Under **Storage > Cookies**, click `https://fantasy.espn.com`.
4. Find `espn_s2` and `SWID` and copy each value.

## Running it

In the repo folder, make a file named `.env` (git ignores it, so it never
gets committed) with these three lines, using your own values:

```
ESPN_LEAGUE_ID=12345678
ESPN_S2=paste-espn_s2-here
ESPN_SWID={PASTE-SWID-HERE}
```

Then run:

```
python3 scripts/fetch_espn.py
```

It tries every season from 2014 to now, saves what it finds, and lists any
season it skipped and any team whose owner it couldn't match to a nickname
(it matches the owner's name on ESPN to `realName` in `players.json`).

Before committing `league-data.json`, open it and check it: everything in it
becomes public on the site. Team names are the group's own content.

If you use Claude Code, make the `.env` file yourself first. Don't paste the
cookie values into the chat.

## When the cookies stop working

The script will say access was denied. Sign in to ESPN again, copy fresh
values into `.env`, and rerun. Logging out of ESPN can reset them.

## Season years

ESPN names a season by the year it ends, so the 2025-26 season is 2026.

## Later: automatic updates (not set up)

A GitHub Action could run this script on a schedule and commit the new file.
The cookies would go in GitHub under repo **Settings > Secrets and variables >
Actions > New repository secret**, named `ESPN_S2` and `ESPN_SWID`. That
Action would commit straight to `main`, which is the live site, so it needs
Matt's OK first.
