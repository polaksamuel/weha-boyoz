#!/usr/bin/env python3
"""Pull the league's season history from ESPN into league-data.json.

What it saves for each season: every team's nickname (from players.json),
ESPN team name, record, points, regular season finish and final finish,
plus who was champion, runner-up and regular season winner.

It never saves real names, ESPN ids, rosters or trades, because the repo
and the website are public.

Setup and steps are in scripts/ESPN_DATA.md. The GitHub job in
.github/workflows/espn-data.yml runs it daily during the season.
"""

import argparse
import datetime
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def load_dotenv(path):
    """Read KEY=value lines from a local .env file (git ignores it)."""
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key.strip(), value)


def current_espn_year(today=None):
    """ESPN names a basketball season by the year it ends (2025-26 = 2026)."""
    today = today or datetime.date.today()
    return today.year + 1 if today.month >= 10 else today.year


def norm(text):
    return " ".join((text or "").lower().split())


def build_name_map(players):
    """Real name (lowercase) -> nickname, from players.json."""
    return {norm(p["realName"]): p["nickname"] for p in players if p.get("realName")}


def nickname_for(owners, name_map):
    """Match a team's ESPN owner to a nickname by their name on ESPN."""
    for owner in owners or []:
        if not isinstance(owner, dict):
            continue
        full = norm(f"{owner.get('firstName', '')} {owner.get('lastName', '')}")
        for candidate in (full, norm(owner.get("displayName"))):
            if candidate in name_map:
                return name_map[candidate]
    return None


def season_record(year, teams, name_map, warnings):
    rows = []
    for t in teams:
        nick = nickname_for(getattr(t, "owners", []), name_map)
        if nick is None:
            warnings.append(f"{year}: couldn't match the owner of '{t.team_name}' to a nickname")
        rows.append({
            "nickname": nick,
            "teamName": t.team_name,
            "wins": t.wins,
            "losses": t.losses,
            "ties": t.ties,
            "pointsFor": t.points_for,
            "pointsAgainst": t.points_against,
            "regularSeasonRank": t.standing or None,
            "finalRank": t.final_standing or None,
        })
    rows.sort(key=lambda r: (r["finalRank"] is None, r["finalRank"] or 0))

    def who(field, rank):
        match = [r for r in rows if r[field] == rank]
        if len(match) != 1:
            return None
        return {"nickname": match[0]["nickname"], "teamName": match[0]["teamName"]}

    return {
        "season": year,
        "champion": who("finalRank", 1),
        "runnerUp": who("finalRank", 2),
        "regularSeasonWinner": who("regularSeasonRank", 1),
        "teams": rows,
    }


def main(argv=None):
    load_dotenv(REPO / ".env")

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--league-id", default=os.environ.get("ESPN_LEAGUE_ID"),
                        help="the number after leagueId= in your ESPN league's web address")
    parser.add_argument("--seasons", choices=["all", "current"], default="all",
                        help="all: every season from --start on (default). "
                             "current: only this season, keeping the rest of the file")
    parser.add_argument("--start", type=int, default=2014, help="first season (default 2014)")
    parser.add_argument("--end", type=int, default=current_espn_year(),
                        help="last season (default: the current one)")
    parser.add_argument("--out", default=str(REPO / "league-data.json"))
    args = parser.parse_args(argv)

    if not args.league_id:
        sys.exit("Missing the league ID. Put ESPN_LEAGUE_ID=... in .env or pass --league-id.")

    try:
        from espn_api.basketball import League
    except ImportError:
        sys.exit("The espn_api package isn't installed. Run: python3 -m pip install espn_api")

    espn_s2 = os.environ.get("ESPN_S2") or None
    swid = os.environ.get("ESPN_SWID") or None
    if not (espn_s2 and swid):
        print("No ESPN_S2 / ESPN_SWID set. That only works if the league is public on ESPN.")

    players = json.loads((REPO / "players.json").read_text())
    name_map = build_name_map(players)

    out_path = Path(args.out)
    old = {}
    if out_path.exists():
        old = json.loads(out_path.read_text())

    years = [args.end] if args.seasons == "current" else list(range(args.start, args.end + 1))

    fetched, warnings, failed, denied = {}, [], [], False
    for year in years:
        try:
            league = League(league_id=int(args.league_id), year=year,
                            espn_s2=espn_s2, swid=swid)
        except Exception as e:  # one bad year shouldn't stop the rest
            # Never print the cookies: the error text from espn_api doesn't hold them.
            failed.append(f"{year}: {type(e).__name__}: {e}")
            if type(e).__name__ == "ESPNAccessDenied":
                denied = True
            continue
        fetched[year] = season_record(year, league.teams, name_map, warnings)
        print(f"{year}: {len(league.teams)} teams")

    # Keep seasons we didn't ask for this time; replace the ones we just pulled.
    merged = {s["season"]: s for s in old.get("seasons", [])}
    merged.update(fetched)
    seasons = [merged[y] for y in sorted(merged)]

    for line in warnings:
        print("Check:", line)
    for line in failed:
        print("Skipped:", line)

    if seasons != old.get("seasons"):
        out = {
            "source": "ESPN Fantasy Basketball",
            "updated": datetime.date.today().isoformat(),
            "seasons": seasons,
        }
        out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
        print(f"\nSaved {len(seasons)} seasons to {out_path}")
    else:
        print("\nNothing changed since the last pull.")

    if denied:
        print("\nESPN refused the login. The ESPN_S2 and ESPN_SWID cookies have probably "
              "expired. Copy fresh ones (see scripts/ESPN_DATA.md).")
        return 1
    if not fetched:
        print("\nCouldn't pull any season from ESPN.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
