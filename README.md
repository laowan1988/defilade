# defilade

Fan field manual for the game **Defilade** (RBGames, Early Access 15 Dec 2026). Static site, 7 pages.

Live: https://defilade.395632882.workers.dev/

## Pages

| Path | Target keyword | Content |
|---|---|---|
| `/` | defilade guide | hub: quick facts, what the game is, screenshot gallery, FAQ |
| `/how-to-play/` | defilade how to play | first five minutes step-by-step, units you use first, why you keep losing |
| `/tips/` | defilade tips | 28 tips from week-one r/DefiladeRTS threads |
| `/units/` | defilade units | squads, vehicles, buildings, fortifications (source-tagged Steam vs Community) |
| `/factions/` | defilade factions | West, East, Rebels — confirmed details only |
| `/release-date/` | defilade release date | date, price, platforms, languages, demo app, review count |
| `/mods/` | defilade mods | Workshop status (none as of 16 Dec 2026), what we checked |

## Data sources

- Steam appdetails API, appid 5246700, fetched 16 Dec 2026 (saved in `steam_appdetails.json`)
- Official Steam store description (mechanics, factions, defenders list)
- r/DefiladeRTS threads `1yc1ixb` (Tips) and `1ycihee` (The Game is not as hard as it seems), 12 Dec 2026 (saved in `tips1.txt`, `tips2.txt`)
- Screenshots hotlinked from Steam's public CDN

## Rebuild

`python build.py` regenerates all 7 pages + robots.txt + sitemap.xml + README.md.

## Rules

- Early Access: nothing is final; do not invent numbers or unit names. Unit table tags every entry `Steam` or `Community`.
- When patching, update the date line (“Updated 16 Dec 2026”) and the review count.
