# Pulling league data from ESPN

`scripts/fetch_espn.py` reads the league from ESPN and saves it to
`league-data.json`: for each season, team names, records, points, regular
season finish, final finish, and the champion, runner-up and regular season
winner. It does not save real names, ESPN ids, rosters or trades.

A GitHub job (`.github/workflows/espn-data.yml`) runs it for you on GitHub's
computers: every morning from October through April, plus any time you press
**Run workflow**. You can also run it yourself on your Mac (see the end).

ESPN has no official API for this. The script uses the same hidden one that
sites like Basketball Monster use, through the
[espn-api](https://github.com/cwendt94/espn-api) Python package. ESPN can
change it without notice.

Everything in `league-data.json` is public, like the rest of the site.

## One-time setup (about 5 minutes, on your Mac)

You need three things: the league ID and two ESPN cookies, `espn_s2` and
`SWID`. The cookies work like a saved ESPN login, so treat them like a
password: they go only into GitHub's secrets, never into a chat, an email or
a file in the repo.

### 1. Find the league ID

Open the league on espn.com. In the address bar, the league ID is the number
after `leagueId=`.

### 2. Copy the two cookies (Chrome on your Mac)

1. Sign in to ESPN Fantasy and open the league.
2. Right-click anywhere on the page and choose **Inspect**.
3. In the panel that opens, click the **Application** tab (if you don't see
   it, click **»** to find it).
4. On the left, open **Cookies** and click `https://fantasy.espn.com`.
5. Find the row named `espn_s2` and copy its value. Then do the same for
   `SWID`. The SWID value includes its curly brackets `{ }`; copy them too.

Keep this tab open while you do step 3.

### 3. Add them to GitHub as secrets

1. Go to github.com/weha-07-boyoz/weha-boyoz.
2. Click **Settings** (top of the repo page).
3. On the left, click **Secrets and variables**, then **Actions**.
4. Click **New repository secret**.
5. Name: `ESPN_S2`. Secret: paste the espn_s2 value. Click **Add secret**.
6. Click **New repository secret** again. Name: `ESPN_SWID`. Secret: paste the
   SWID value. Click **Add secret**.
7. Once more. Name: `ESPN_LEAGUE_ID`. Secret: the league ID number. Click
   **Add secret**.

GitHub hides secrets after you save them. Nobody, including you, can read them
back, and the job never prints them.

### 4. Run it the first time

1. Click the **Actions** tab at the top of the repo. If GitHub asks, allow
   workflows to run.
2. On the left, click **Update ESPN league data**.
3. Click **Run workflow**, tick **Pull every season again**, then click the
   green **Run workflow** button.
4. Wait a minute or two. A green check means it worked and `league-data.json`
   is saved. A red X means it didn't; click it to see why.

After that, it runs by itself every morning during the season. Each run only
pulls the current season and saves the file only if something changed.

## When something goes wrong

**GitHub emails you that the job failed.** Open the run and look for this
line: "ESPN refused the login." That means the cookies expired (logging out of
ESPN can reset them). Copy fresh ones (step 2), then in GitHub go to
**Settings > Secrets and variables > Actions**, click the pencil next to
`ESPN_S2` and `ESPN_SWID`, paste the new values and save. Then press
**Run workflow** again.

In early October the job may fail until the league is renewed on ESPN for the
new season. That's expected.

**GitHub paused the job.** GitHub turns off scheduled jobs on public repos
after 60 days with no changes to the repo, which can happen over the summer.
To turn it back on: **Actions** tab > **Update ESPN league data** > click
**Enable workflow** in the banner.

**ESPN changed something and it stopped working for good.** Check the
espn-api package for an update, and change the version number in
`.github/workflows/espn-data.yml`.

## Changing the schedule

The `cron` line in `.github/workflows/espn-data.yml` sets it. Today it's
`0 10 * 1-4,10-12 *`: 10:00 UTC every day in January to April and October to
December.

## Running it on your Mac instead

In the repo folder, make a file named `.env` (git ignores it, so it never gets
committed) with these lines, using your own values:

```
ESPN_LEAGUE_ID=12345678
ESPN_S2=paste-espn_s2-here
ESPN_SWID={PASTE-SWID-HERE}
```

Then run:

```
python3 -m pip install espn_api
python3 scripts/fetch_espn.py
```

Add `--seasons current` to pull only this season. If you use Claude Code, make
the `.env` file yourself first. Don't paste the cookie values into the chat.

## Season years

ESPN names a season by the year it ends, so the 2025-26 season is 2026.
