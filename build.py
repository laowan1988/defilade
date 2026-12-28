# -*- coding: utf-8 -*-
"""Build the Defilade fan guide site (defilade.395632882.workers.dev).

Pages
  index.html                  -> defilade guide / defilade game
  how-to-play/index.html      -> defilade how to play
  tips/index.html             -> defilade tips
  units/index.html            -> defilade units
  factions/index.html         -> defilade factions
  release-date/index.html     -> defilade release date / price / demo
  mods/index.html             -> defilade mods
Facts from Steam appdetails API (appid 5246700, fetched 16 Dec 2026) and the
official store description. Community tips from r/DefiladeRTS threads
(1yc1ixb, 1ycihee, 12 Dec 2026).
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://defilade.395632882.workers.dev"
STEAM = "https://store.steampowered.com/app/5246700/Defilade/"
IMG = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5246700/"
S1 = IMG + "dcdf6374da09a4a4caab50d65a958af6ec5d3d08/ss_dcdf6374da09a4a4caab50d65a958af6ec5d3d08.1920x1080.jpg"
S2 = IMG + "4b692157c16ef8aa9d166a6968fe899e40264208/ss_4b692157c16ef8aa9d166a6968fe899e40264208.1920x1080.jpg"
S3 = IMG + "56a83dc93d4e201cada30bcedc1aeecdd4d642b0/ss_56a83dc93d4e201cada30bcedc1aeecdd4d642b0.1920x1080.jpg"
S5 = IMG + "6e7dac5b69113ba1ea7d3104f4a1fb2b091b3c26/ss_6e7dac5b69113ba1ea7d3104f4a1fb2b091b3c26.1920x1080.jpg"

CSS = r"""
:root{--bg:#0c0f0a;--bg2:#10150c;--panel:#141a0f;--panel2:#1a2113;--line:#2a3420;--line2:#3d4a2c;--ink:#e8e6d7;--muted:#a2a98b;--dim:#6f7759;--accent:#c7d86b;--accent2:#ff6a3d;--mono:ui-monospace,"SFMono-Regular",Menlo,Consolas,"Liberation Mono",monospace}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.68;font-size:16px;background-image:linear-gradient(rgba(42,52,32,.28) 1px,transparent 1px),linear-gradient(90deg,rgba(42,52,32,.28) 1px,transparent 1px);background-size:100% 64px,64px 100%;background-attachment:fixed}
a{color:var(--accent)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px}
header.hud{position:sticky;top:0;z-index:50;background:rgba(12,15,10,.95);border-bottom:1px solid var(--line)}
header.hud .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 22px;flex-wrap:wrap}
.brand{font-family:var(--mono);font-size:13px;letter-spacing:.14em;text-decoration:none;color:var(--ink);white-space:nowrap}
.brand b{color:var(--accent);font-weight:700}
.brand span{color:var(--dim)}
nav.main a{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-decoration:none;margin-left:15px;padding-bottom:2px;border-bottom:1px solid transparent}
nav.main a:hover,nav.main a.on{color:var(--accent);border-bottom-color:var(--accent)}
.hero{position:relative;height:430px;overflow:hidden;border-bottom:1px solid var(--line)}
.hero img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(1.05) contrast(1.02)}
.hero .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,15,10,.28) 0%,rgba(12,15,10,.55) 45%,rgba(12,15,10,.96) 100%)}
.hero .htxt{position:absolute;left:0;right:0;bottom:0}
.hero .htxt .wrap{padding-bottom:26px}
.kicker{font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--accent);text-transform:uppercase;margin-bottom:8px}
.hero h1{font-size:34px;line-height:1.22;letter-spacing:-.3px;max-width:820px;text-shadow:0 2px 18px rgba(0,0,0,.8)}
.hero p.lede{margin-top:10px;max-width:760px;color:#d5d9c3}
main{padding-bottom:20px}
.crumbs{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--dim);padding:20px 0 0;text-transform:uppercase}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--accent)}
.pagehead{padding:10px 0 6px}
.pagehead h1{font-size:31px;line-height:1.22;letter-spacing:-.3px;margin-bottom:10px}
.lede{color:var(--muted);font-size:17px;max-width:780px}
section.blk{margin:34px 0}
h2{font-family:var(--mono);font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);margin-bottom:12px;display:flex;align-items:baseline;gap:10px}
h2 .idx{color:var(--accent);font-size:12px}
h3{font-size:17px;margin:18px 0 6px;color:var(--ink)}
p{color:var(--muted);margin-bottom:12px}
p b,li b,td b{color:var(--ink)}
ul,ol{color:var(--muted);padding-left:20px;margin-bottom:12px}
li{margin-bottom:6px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px;margin:22px 0 0}
.fact{background:var(--panel);border:1px solid var(--line);padding:12px 14px;position:relative}
.fact b{display:block;font-family:var(--mono);font-size:19px;color:var(--accent);letter-spacing:-.2px;line-height:1.3}
.fact span{font-size:12px;color:var(--dim);display:block;margin-top:2px}
.panel{position:relative;background:var(--panel);border:1px solid var(--line);padding:18px 20px;margin:14px 0}
.panel::before{content:"";position:absolute;left:-1px;top:-1px;width:9px;height:9px;border-left:2px solid var(--accent);border-top:2px solid var(--accent)}
.panel::after{content:"";position:absolute;right:-1px;bottom:-1px;width:9px;height:9px;border-right:2px solid var(--accent);border-bottom:2px solid var(--accent)}
.note{border-left:3px solid var(--accent2);background:#1d140d;padding:11px 15px;font-size:14px;color:#e3cdb9;margin:14px 0}
.note b{color:#ffb08d}
table{width:100%;border-collapse:collapse;font-size:14.5px;margin:12px 0 18px;background:var(--panel)}
th,td{text-align:left;padding:9px 11px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.8px;color:var(--dim);background:var(--panel2);font-weight:600;white-space:nowrap}
td:first-child{white-space:nowrap}
td b{font-weight:600}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:10px;margin-top:14px}
.card{display:block;text-decoration:none;background:var(--panel);border:1px solid var(--line);padding:16px 18px;position:relative;transition:border-color .12s}
.card:hover{border-color:var(--accent)}
.card b{display:block;color:var(--accent);font-family:var(--mono);font-size:13px;letter-spacing:.1em;text-transform:uppercase;margin-bottom:4px}
.card span{display:block;color:var(--muted);font-size:14px}
.card em{display:block;font-style:normal;color:var(--dim);font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;margin-top:8px}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:10px;margin-top:14px}
.gallery figure{background:var(--panel);border:1px solid var(--line);padding:0}
.gallery img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.gallery figcaption{font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;color:var(--dim);padding:8px 10px;text-transform:uppercase}
.btnrow{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.btn{display:inline-block;font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);border:1px solid var(--accent);padding:10px 16px;text-decoration:none}
.btn:hover{background:var(--accent);color:#11150c}
.btn.alt{color:var(--muted);border-color:var(--line2)}
.btn.alt:hover{background:var(--panel2);color:var(--ink)}
.src{font-family:var(--mono);font-size:10px;letter-spacing:.06em;border:1px solid var(--line2);color:var(--dim);padding:1px 5px;white-space:nowrap;text-transform:uppercase}
details.faq{border-bottom:1px solid var(--line);padding:12px 0}
details.faq summary{cursor:pointer;color:var(--ink);font-weight:600;font-size:15.5px;list-style:none}
details.faq summary::before{content:"+ ";color:var(--accent);font-family:var(--mono)}
details.faq[open] summary::before{content:"− "}
details.faq p{margin:8px 0 0;font-size:14.5px}
.steps{counter-reset:step;list-style:none;padding:0}
.steps li{position:relative;padding:0 0 14px 44px;margin:0;border-left:1px solid var(--line2);margin-left:14px}
.steps li:last-child{border-left-color:transparent}
.steps li::before{counter-increment:step;content:counter(step,decimal-leading-zero);position:absolute;left:-15px;top:0;background:var(--bg);border:1px solid var(--accent);color:var(--accent);font-family:var(--mono);font-size:11px;width:29px;height:29px;display:flex;align-items:center;justify-content:center}
.steps li b{display:block;color:var(--ink)}
.tips{counter-reset:tip;list-style:none;padding:0}
.tips li{counter-increment:tip;position:relative;padding:0 0 12px 44px;border-bottom:1px dashed var(--line);margin-bottom:12px}
.tips li::before{content:counter(tip,decimal-leading-zero);position:absolute;left:0;top:1px;font-family:var(--mono);font-size:12px;color:var(--accent);border:1px solid var(--line2);padding:2px 5px}
footer{border-top:1px solid var(--line);margin-top:52px;padding:22px 0 40px;font-family:var(--mono);font-size:11.5px;letter-spacing:.02em;color:var(--dim)}
footer p{margin-bottom:8px;font-size:11.5px;color:var(--dim)}
footer a{color:var(--muted)}
.toplink{display:inline-block;margin-top:18px;font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase}
@media (max-width:720px){
  .hero{height:360px}
  .hero h1{font-size:25px}
  .pagehead h1{font-size:24px}
  header.hud .wrap{padding:10px 14px}
  nav.main a{margin-left:10px;font-size:10.5px}
  .wrap{padding:0 14px}
  td:first-child{white-space:normal}
}
"""

CSS += """
.legal{max-width:820px}
.legal h2{font-family:inherit;font-size:19px;letter-spacing:-.2px;text-transform:none;color:var(--ink);display:block;margin:26px 0 8px}
.legal h2 .idx{display:none}
.legal p,.legal li{font-size:15.5px}
.legal ul{padding-left:20px;margin-bottom:12px;color:var(--muted)}
.legal .updated{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--dim);margin-bottom:18px;text-transform:uppercase}
.legal .box{background:var(--panel);border:1px solid var(--line);padding:14px 16px;margin:14px 0}
.legal a{color:var(--accent)}
.legal-links a{color:var(--muted)}
"""

NAV = """<header class="hud">
  <div class="wrap">
    <a class="brand" href="/"><b>DEFILADE</b> <span>// FIELD MANUAL</span></a>
    <nav class="main">
      <a href="/how-to-play/"$c1>How to play</a>
      <a href="/tips/"$c2>Tips</a>
      <a href="/units/"$c3>Units</a>
      <a href="/factions/"$c4>Factions</a>
      <a href="/release-date/"$c5>Release</a>
      <a href="/mods/"$c6>Mods</a>
    </nav>
  </div>
</header>"""

FOOTER = """<footer>
  <div class="wrap">
    <p>Unofficial fan field manual for Defilade (RBGames, 2026). Not affiliated with or endorsed by RBGames or Valve.</p>
    <p>Sources: <a href="https://store.steampowered.com/app/5246700/Defilade/" rel="nofollow noopener" target="_blank">Defilade on Steam</a> (store page + appdetails API, fetched 16 Dec 2026), official Steam description, and community threads on <a href="https://www.reddit.com/r/DefiladeRTS/" rel="nofollow noopener" target="_blank">r/DefiladeRTS</a>. Screenshots belong to RBGames and are shown via Steam's public CDN.</p>
    <p class="legal-links"><a href="/about/">About</a> · <a href="/contact/">Contact</a> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms</a></p>
    <p>Defilade is in Early Access: numbers, balance and the unit roster change with patches. Check the in-game tooltips and patch notes before you act on anything here.</p>
  </div>
</footer>"""


def page(slug, title, desc, body, active=""):
    cls = {k: ' class="on"' if k == active else "" for k in ["c1", "c2", "c3", "c4", "c5", "c6"]}
    shell = NAV
    for k, v in cls.items():
        shell = shell.replace("$" + k, v)
    canonical = BASE + ("/" if slug == "" else "/" + slug + "/")
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="ga4-id" content="G-0XXDM1GD7R">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<style>
%s
</style>
</head>
<body>
%s
<main>
%s
</main>
%s
<script src="/cookie-consent.js" defer></script>
<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "9f7d0462ab944d73a42fec5d67b5bcf8"}'></script>
</body>
</html>
""" % (title, desc, canonical, CSS, shell, body, FOOTER)


def crumbs(label):
    return '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Defilade Field Manual</a> / %s</nav>' % label


def more(links):
    cards = "\n".join(
        '<a class="card" href="%s"><b>%s</b><span>%s</span></a>' % (u, t, d) for (u, t, d) in links
    )
    return '<section class="blk"><h2><span class="idx">→</span>More from the manual</h2><div class="cards">%s</div></section>' % cards


# ===========================================================================
# HOME
# ===========================================================================
home_body = """
<div class="hero">
  <img src="%s" alt="Defilade gameplay — tanks and infantry assaulting a snow-covered trench line" fetchpriority="high">
  <div class="shade"></div>
  <div class="htxt">
    <div class="wrap">
      <div class="kicker">Field Manual · Early Access · Updated 27 Dec 2026</div>
      <h1>Defilade Guide — How to Play, Tips, Units &amp; Release Date</h1>
      <p class="lede">A modern-day real-time strategy game from RBGames where every soldier uses cover on its own. Out now in Early Access on Steam — $19, three factions, and a short tutorial that leaves you guessing. This is the manual the game does not give you.</p>
    </div>
  </div>
</div>

<div class="wrap">

  <div class="facts">
    <div class="fact"><b>15 Dec 2026</b><span>Early Access launch</span></div>
    <div class="fact"><b>$19.00</b><span>Steam, Windows + macOS</span></div>
    <div class="fact"><b>3</b><span>factions: West, East, Rebels</span></div>
    <div class="fact"><b>5,162</b><span>Steam user reviews (Dec 21)</span></div>
    <div class="fact"><b>EN / 简中</b><span>full audio on both</span></div>
    <div class="fact"><b>12 days</b><span>since release at time of writing</span></div>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>What kind of game is Defilade?</h2>
    <p><b>Defilade is a real-time strategy game set in the modern day</b>, built around what the developer calls a smart AI soldier system. Instead of you clicking each soldier into a firing position, the infantry think and plan on their own: nearly every object on the map — vehicles, standing or blown-off trees — becomes cover; they heal, plan rescues, garrison buildings and roofs, fight through tunnels and trenches, and medics carry casualties out on stretchers.</p>
    <p>Three factions — <b>West, East and Rebels</b> — fight across advanced trench warfare, urban combat and the desert plains. The Frontlines mode throws a massive, large-scale battle at you where the front line moves in real time. There is single-player, multiplayer with PvP and co-op, and the Rebels play like a wild card with improvised weapons, tunnel networks, IEDs and exploding land drones.</p>
    <div class="note"><b>Early Access, 12 days old.</b> The game launched on 15 December 2026 and has shipped ten updates through v0.1.277 — highlights: KA-52 attack helicopter for East, Quick Match, ambulance medics, pop smoke, an in-game Wiki, tank/mortar balance (v0.1.250), saved games for single-player modes (v0.1.256), tank Direct Fire, drawn reverse paths and a Rebel tunnel barracks (v0.1.261), the Christmas speed update (25 Dec), the GAMBIT AI commander (v0.1.275) and a fixes-only v0.1.277 (26 Dec: zoom keys, tunnel-barracks selection, saves keeping Ctrl groups, ATGM teams firing on their own). The standalone demo was decommissioned on 19 December 2026. Balance, AI difficulty and unit rosters keep changing — treat every number on this site as a snapshot of 27 December 2026.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Start here</h2>
    <div class="cards">
      <a class="card" href="/how-to-play/"><b>Field Manual 01</b><span>How to play — the first five minutes, FOBs, trenches, supply and medics, step by step.</span><em>defilade how to play</em></a>
      <a class="card" href="/tips/"><b>Field Manual 02</b><span>28 tips from week one — difficulty, openings, trench war, command tricks and mistakes.</span><em>defilade tips</em></a>
      <a class="card" href="/units/"><b>Field Manual 03</b><span>Units &amp; buildings — every squad, vehicle, emplacement and structure named so far.</span><em>defilade units</em></a>
      <a class="card" href="/factions/"><b>Field Manual 04</b><span>Factions — West, East and Rebels: what is confirmed, and why the Rebels are the wild card.</span><em>defilade factions</em></a>
      <a class="card" href="/release-date/"><b>Field Manual 05</b><span>Release date, price, platforms, languages, the demo and the review count.</span><em>defilade release date</em></a>
      <a class="card" href="/mods/"><b>Field Manual 06</b><span>Mods — Steam Workshop status, what exists today and what does not.</span><em>defilade mods</em></a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Screenshots from the store page</h2>
    <div class="gallery">
      <figure><img src="%s" alt="Defilade screenshot: infantry and an armoured vehicle crossing a snow trench line under rocket fire" loading="lazy"><figcaption>Assault on a snow trench line — Defilade</figcaption></figure>
      <figure><img src="%s" alt="Defilade screenshot: tanks and infantry fighting through a desert town with explosions in the street" loading="lazy"><figcaption>Urban combat, desert town — Defilade</figcaption></figure>
      <figure><img src="%s" alt="Defilade screenshot: explosion next to a tank on a road through a snowy field with tank traps" loading="lazy"><figcaption>Tank traps and open ground — Defilade</figcaption></figure>
      <figure><img src="%s" alt="Defilade screenshot: rockets flying over a snow-covered industrial plant with rail tracks" loading="lazy"><figcaption>Industrial sector under rocket fire — Defilade</figcaption></figure>
    </div>
    <p style="margin-top:10px;font-size:12.5px;color:var(--dim)">Screenshots from the official Steam store page (RBGames).</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Common questions</h2>
    <details class="faq"><summary>When did Defilade come out?</summary><p>15 December 2026, in Early Access on Steam for Windows and macOS. It costs $19.00.</p></details>
    <details class="faq"><summary>How many factions does Defilade have?</summary><p>Three: West, East and Rebels. The Rebels are the irregular faction — improvised weaponry, tunnel networks, guerrilla warfare, IEDs and exploding land drones.</p></details>
    <details class="faq"><summary>Is Defilade single-player or multiplayer?</summary><p>Both. The Steam page lists single-player, multiplayer, online PvP and online co-op. Early players describe playing skirmish matches against AI opponents with an adjustable difficulty percentage, and the Frontlines mode is a large-scale conflict mode.</p></details>
    <details class="faq"><summary>Does Defilade have Simplified Chinese?</summary><p>Yes — English and Simplified Chinese, both with full audio support.</p></details>
    <details class="faq"><summary>Is there a Defilade demo?</summary><p>Not any more — the standalone demo (app 5592220) was decommissioned on 19 December 2026 (RBGames said it was too outdated). The full Early Access game is $19 — details on the <a href="/release-date/">release date page</a>.</p></details>
    <details class="faq"><summary>Does Defilade support mods?</summary><p>The Steam page lists no Steam Workshop as of 18 December 2026. See the <a href="/mods/">mods page</a> for what we checked.</p></details>
  </section>

  <section class="blk" id="patch-notes">
    <h2><span class="idx">05</span>Patch notes (16–26 Dec 2026)</h2>
    <ul>
      <li><b>v0.1.277 (26 Dec):</b> a fixes release, mostly from player reports. New: zoom with the <b>+ and − keys</b>; as Rebels, click a <b>tunnel barracks</b> in tunnel view to choose where a squad trains; point at a base or building to see whose it is; bug reports take 1,500 characters and attach your selection, connection and mod status. Saves: Ctrl+number groups are saved with the game; <b>FRONTLINES CARRY ON</b> keeps your walls, helipads, medic tents, bunkers and outposts; stuck saves stop by themselves. Soldiers: getting out of walled yards, trench digging and hatch use, <b>ATGM teams fire on their own</b>, wounded treated inside houses, morale fallback announced. Vehicles: rocket launchers hit close targets, diggers and supply trucks use your bridge tank's bridge. Performance: big group orders no longer stutter and hundreds of selected soldiers cost far less FPS.</li>
      <li><b>v0.1.275 (25 Dec):</b> <b>GAMBIT</b>, a new AI commander, is in the game for everyone — skirmish 1v1 to 3v3 and three-sided matches, single player and lobbies. He gathers his army before he attacks, comes around the side and raids your bases. All the older bots are still on the list; pick one with the arrows on the bot's seat.</li>
      <li><b>Christmas update (25 Dec):</b> the biggest speed update so far — big battles run much faster (Defend and Frontlines now use a second core on Windows; about 6 GB free RAM, 8 GB on the largest maps). New <b>Realistic Autumn V2</b> map generator (lakes, hills, towns and a city; Classic is one arrow away). New explosions for artillery and carpet bombs. <b>PULL DOWN</b> your own buildings: press PULL DOWN twice, then select soldiers and right-click it — you get half of a building's cost back, a tower returns all that is left, and an outpost's soldiers rejoin your army. Army cap is off by default (still settable, including 35 and 50). Faster menus; online matches run on the host's PC; medics, ambulances, ATGM line-of-sight, squad pathing and multi-player loading fixes. Infantry mode is coming to single player next.</li>
      <li><b>v0.1.261 (21 Dec):</b> <b>tank Direct Fire</b> is back — select a tank, press F (or the Direct Fire button), aim with the mouse and left-click to fire one round where you point; right-click still drives it while aiming. Tanks now <b>reverse along a path you draw</b> (right-click and hold on the tank, drag behind it, release) almost as fast as forward. <b>Rebels can dig a tunnel barracks</b> into a tunnel wall — it trains squads 4 times slower and they come out underground. Also: crash fix for AMD Radeon RX 5000 cards, a hotkeys button at the top of options, soldiers run for nearby cover before going prone, units say why they cannot fire, river moves take the nearest bridge, IEDs set in 4 s (was 11 s), co-op orders fixed, bots no longer drive off your ammo trucks.</li>
      <li><b>v0.1.256 (20 Dec):</b> <b>saved games</b> — save a single-player match from the pause menu (SAVE GAME) and resume with LOAD GAME in skirmish, sandbox, FRONTLINES and DEFEND. Saves live under SINGLE PLAYER → SAVED GAMES; RECOVER PREVIOUS SAVE restores the prior copy. Saving is off in multiplayer.</li>
      <li><b>19 Dec:</b> the standalone <b>demo was decommissioned</b> — RBGames said it was too outdated to represent the Early Access build.</li>
      <li><b>v0.1.250 (18 Dec):</b> map edges now roll into fog (snow, desert, grassland); <b>tanks ~20%% stronger</b> (3 front shells or 4 rockets to destroy), +10%% range and a stronger hull MG; BMP/Bradley +20%% range; mortars reach twice as far (250 m) except in FRONTLINES.</li>
      <li><b>v0.1.249 (17 Dec):</b> new <b>Wiki</b> on the main menu — explains game modes, supply, orders, how soldiers fight, the wounded, prisoners and ranks, with a page for every building, defence and unit.</li>
      <li><b>v0.1.248 (17 Dec):</b> the match-found card stays up while the match is set up, with a timer and the option to leave while waiting.</li>
      <li><b>v0.1.247 (17 Dec):</b> <b>Quick Match</b> on the multiplayer page (1v1 or 2v2; skirmish RTS, Frontlines or any game), plus ambulance medics and pop smoke.</li>
      <li><b>v0.1.246 (16 Dec):</b> <b>KA-52 attack helicopter</b> joins the East, bought at the helipad; the one-way drone gets its own card for East and Rebels.</li>
    </ul>
  </section>

</div>
""" % (S1, S1, S2, S3, S5)

home = page(
    "",
    "Defilade Guide (2026) — How to Play, Tips, Units & Release",
    "Defilade fan field manual: how to play, 28 tips from week one, units, factions and release info. Early Access, out 15 Dec 2026 on Steam ($19).",
    home_body,
    active="",
)

# ===========================================================================
# HOW TO PLAY
# ===========================================================================
howto_body = """
<div class="wrap">
""" + crumbs("How to play") + """
  <div class="pagehead">
    <h1>Defilade How to Play — A Beginner's Guide</h1>
    <p class="lede">Defilade's tutorial is short and the AI does not wait for you. This guide walks the first five minutes the way experienced players do: grab the middle, get a FOB and supply running, put a trench line in front of it, then let your soldiers do what they are good at.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>The idea in 30 seconds</h2>
    <p>You command a modern force — dig in, build up and push the front line. Your infantry is not puppeted: the soldiers pick cover, throw grenades, heal, drag wounded comrades and run rescue drills themselves. Your job is the bigger picture: <b>where the FOB goes, where the trenches go, which squads fill them, and when to attack.</b></p>
    <ul>
      <li><b>FOBs</b> are your economy — they generate the money you spend on units and buildings (players report spamming them out early).</li>
      <li><b>Outposts</b> push your control forward towards the capture points.</li>
      <li><b>A digger (excavator)</b> digs the trench network that the outposts and the FOB sit inside.</li>
      <li><b>Barracks</b> produces squads. <b>Medical tent</b> heals and replenishes them.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Your first five minutes, step by step</h2>
    <ol class="steps">
      <li><b>Send your starting infantry straight to the middle point.</b> A full squad beats the first AI wave of AT units and machine gunners. If the AI gets there first, get into cover, shoot the capture team, and flank.</li>
      <li><b>Send the digger down to the village edge and drop a FOB immediately.</b> If you can place it within outpost range of two of the closest points, do that — it makes the next objective easier.</li>
      <li><b>Buy supply lorries / supply trucks while it builds.</b> Players say buying as many as you can early is what keeps construction and the FOB economy moving.</li>
      <li><b>Build an outpost facing the enemy</b> and start filling it — machine gunners, medics, RPG units, mortar, an observer, drone pilots.</li>
      <li><b>Barracks next, then a rifle squad and an AT squad.</b> Park the AT squad in cover on the path enemy diggers and vehicles will take. Send the rifle squad to actually capture the point — and turn Auto Decision Mode off for that push (see <a href="/tips/">tips</a>).</li>
      <li><b>Get the digger out before the enemy AT arrives,</b> put it on the next outpost, and start the second outpost covering the other point.</li>
      <li><b>Medical tent and ambulance.</b> Put three medics at the tent. Select a hurt squad and right-click the tent: they heal and replenish.</li>
      <li><b>Expand: connect outposts with trenches, build bunkers along them, and add another FOB</b> to grow income. When you can afford it, a tank parked out of sight behind the village turns the first enemy armoured push into a graveyard.</li>
    </ol>
    <p style="font-size:12.5px;color:var(--dim)">Opening adapted from community write-ups by players ColeMidnight and CartridgeCrusader23 on r/DefiladeRTS (12 Dec 2026) plus official mechanics.</p>
  </section>

  <div class="note"><b>Latest: v0.1.277 fixes patch (26 Dec 2026).</b> Zoom with the + and − keys; Rebels pick a tunnel barracks in tunnel view; saves keep your Ctrl+number groups and FRONTLINES CARRY ON keeps the base pieces you built; ATGM teams fire on their own; diggers and supply trucks use your bridge tank's bridge. From 25 Dec: the Christmas speed update (much faster big battles, Realistic Autumn V2 maps, pull-down refunds) and v0.1.275 (GAMBIT AI commander). From v0.1.261: tank Direct Fire (F) and reverse paths you draw; from v0.1.256: saved games in single player.</div>

  <section class="blk">
    <h2><span class="idx">03</span>The units you will actually use first</h2>
    <table>
      <thead><tr><th>What</th><th>Role</th><th>Notes</th></tr></thead>
      <tbody>
        <tr><td><b>Digger</b></td><td>Construction vehicle</td><td>Builds FOBs, outposts, trenches and structures. Faster than infantry across terrain. Protect it — enemy AT hunts it.</td></tr>
        <tr><td><b>FOB</b></td><td>Base / economy</td><td>Generates money and anchors your line. Upgrade it to unlock artillery.</td></tr>
        <tr><td><b>Outpost</b></td><td>Forward position</td><td>Push these toward capture points. Players fill them with machine gunners, medics, RPGs, mortars and observers.</td></tr>
        <tr><td><b>Barracks</b></td><td>Production</td><td>Trains rifle squads and AT squads. (Players note: do not spam full rifle squads — they are slow and manpower-hungry.)</td></tr>
        <tr><td><b>Trenches + bunkers</b></td><td>Defence</td><td>Connect outposts and FOBs so attackers walk into fire. Troops automatically hide in bunkers when artillery lands.</td></tr>
        <tr><td><b>Rifle squad</b></td><td>Assault / capture</td><td>Take and hold the point; better on the move than static.</td></tr>
        <tr><td><b>AT squad</b></td><td>Anti-armour</td><td>Intercepts enemy vehicles and diggers — and shoots down helicopters.</td></tr>
        <tr><td><b>Machine gunner / RPG</b></td><td>Trench infantry</td><td>Cheap, quick to produce, work the line while squads sit in cover.</td></tr>
        <tr><td><b>Mortar / howitzer</b></td><td>Indirect fire</td><td>Available from your FOB / outposts; counter enemy artillery and shell infantry in trenches.</td></tr>
        <tr><td><b>Medic / medical tent</b></td><td>Sustain</td><td>Pick up wounded — a saved wounded soldier is not lost to the other side.</td></tr>
        <tr><td><b>Drone operator</b></td><td>Recon / drones</td><td>Operates drones (FPV strikes) — and can be controlled manually.</td></tr>
        <tr><td><b>Tank / IFV / AA vehicle</b></td><td>Armour</td><td>Support infantry and protect the digger; AA vehicles shoot drones; vehicles return to the FOB to rearm.</td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Why you keep losing (and the fix)</h2>
    <ul>
      <li><b>"The AI is impossible."</b> Players say the same — then win at 150% and 200% after fixing the opening. Set AI difficulty to 50% for your first games, then 75%.</li>
      <li><b>Passive start.</b> If you sit back, the AI sets the pace. The winning pattern is aggressive infrastructure: FOB → trenches → outpost → barracks → first tank behind the lines.</li>
      <li><b>Not enough supply.</b> Supply drops and lorries decide who can keep rebuilding; players stress taking them and denying the enemy's.</li>
      <li><b>Auto Decision Mode in the wrong place.</b> Leave it on to let the AI soldiers pick their drills automatically; turn it off when you need a squad to do something quickly.</li>
      <li><b>Full rifle squads in trenches.</b> Use machine gunners and RPG units to man the line, and save full squads for assaulting.</li>
    </ul>
  </section>

""" + more([
    ("/tips/", "Tips", "28 things that make the game easier."),
    ("/units/", "Units & buildings", "Full list named so far."),
    ("/factions/", "Factions", "West, East and Rebels."),
]) + """
</div>
"""

howto_html = page(
    "how-to-play",
    "Defilade How to Play — Beginner's Guide (Early Access)",
    "Step-by-step Defilade beginner guide: first five minutes, FOBs, outposts, trenches, supply, medics, squads and armour.",
    howto_body, active="c1",
)

# ===========================================================================
# TIPS
# ===========================================================================
tips_body = """
<div class="wrap">
""" + crumbs("Tips") + """
  <div class="pagehead">
    <h1>Defilade Tips — 28 Tricks From the First Week</h1>
    <p class="lede">Defilade is six days old and its tutorial is thin. These are the tricks early players posted — and the ones they learned the hard way — collected from r/DefiladeRTS and the official feature list. Numbers are a 16 December 2026 snapshot of an Early Access build.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Difficulty and mindset</h2>
    <ol class="tips">
      <li><b>Drop the AI difficulty to 50% while you learn.</b> Players learning the opening recommend it; move to 75% then 100% as it clicks.</li>
      <li><b>Don't judge the game by the tutorial.</b> It is short and skips the things that actually win: economy, trenches and the opening race.</li>
      <li><b>Playing defensive does not work early.</b> The biggest early mistake is letting the AI dictate the pace. Be aggressive with infrastructure and territory from minute zero.</li>
      <li><b>People beat 150% and 200% bots.</b> The gap is the opening plan, not click speed.</li>
    </ol>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>The opening</h2>
    <ol class="tips" start="5" style="counter-reset:tip 4">
      <li><b>Race your starting infantry to the middle point.</b> The AI's first units are AT and machine gunners that a full squad tears apart.</li>
      <li><b>Lost the race? Don't retreat.</b> Get in cover, shoot the capturing team, flank with one soldier, grenade and smoke — then counter-attack.</li>
      <li><b>Digger down first, FOB on the village edge.</b> Put it within outpost range of two close points when you can.</li>
      <li><b>Buy supply lorries immediately,</b> while the digger is still travelling.</li>
      <li><b>Outposts face the enemy, never the back of your base.</b> Fill them as soon as they stand.</li>
      <li><b>Barracks, then AT squad on the intercept path.</b> Enemy diggers are coming for your FOB the moment your building is up.</li>
      <li><b>Move the digger out as soon as the barracks finishes.</b> Start the second outpost — covering the other point.</li>
      <li><b>First tank goes behind the village out of sight.</b> The AI's first armoured push (BMPs, tanks) runs into it.</li>
    </ol>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Trench war and defence</h2>
    <ol class="tips" style="counter-reset:tip 12">
      <li><b>Build bunkers inside the trench line.</b> Troops automatically hide in them when artillery comes in.</li>
      <li><b>Netting over positions protects from FPV drone strikes.</b> That is the official use for it.</li>
      <li><b>Layer the dirt-cheap defences:</b> mines, barbed wire, tank traps and machine gun nests get their money back against AI infantry waves.</li>
      <li><b>Connect outposts with trenches</b> so the AI's flanking attempts get shot from the side.</li>
      <li><b>Man the line with machine gunners and RPG units.</b> They are cheap and fast; full squads are slow and eat manpower.</li>
      <li><b>Deny the enemy manpower.</b> A 150% player's rule: if the AI has no infantry to spend with, its money doesn't save it.</li>
      <li><b>Expect the mechanised punch.</b> Spread AT units in cover; they also shoot down helicopters. Build your own vehicles once you can.</li>
    </ol>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Command tricks</h2>
    <ol class="tips" style="counter-reset:tip 19">
      <li><b>Turn Auto Decision Mode off when speed matters.</b> With it on, soldiers choose their drills and can take forever; turn it off for captures and assaults.</li>
      <li><b>Heal squads by right-clicking the medical tent.</b> Select the squad, right-click the tent — they patch up and replenish. Keep three medics at the tent.</li>
      <li><b>Saved wounded = points saved.</b> Players report that a wounded man picked up and saved is not lost from your score.</li>
      <li><b>Right-click a drone operator to fly the drone yourself;</b> press Esc while it is in the air for the expanded controls.</li>
      <li><b>Vehicles rearm themselves at the FOB.</b> Build one close enough to the front and you won't have to drag them back.</li>
    </ol>
    <div class="note"><b>Newest: v0.1.277 (26 Dec) is a fixes patch</b> — zoom with + / −, pick a tunnel barracks in tunnel view, saves now keep Ctrl groups, ATGM teams fire on their own. From 25 Dec: big battles run much faster on a second core; new <b>Realistic Autumn V2</b> maps; you can <b>pull down your own buildings</b> for half the cost back (press PULL DOWN twice, then right-click with soldiers selected); the army cap is off by default; and a new AI commander, <b>GAMBIT</b>, gathers his army, flanks and raids your base in skirmish. Tanks still have Direct Fire (F) and drawn reverse paths from v0.1.261.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">05</span>Mistakes that cost whole games</h2>
    <ol class="tips" style="counter-reset:tip 24">
      <li><b>Never park your ammo vehicle next to a building your troops occupy.</b> It explodes and the building goes with it.</li>
      <li><b>Sniper teams love high buildings.</b> A safe roof turns them into a one-squad checkpoint.</li>
      <li><b>AA vehicles shoot down drones — AT squads shoot down helicopters.</b> Keep at least one of each near your key position.</li>
      <li><b>Fight the enemy's artillery, don't just endure it.</b> Counter-battery with your own guns; airburst shells in their FOB and trenches slow their infantry to a crawl.</li>
    </ol>
    <div class="note"><b>Heads-up:</b> the game is in Early Access and has already had balance patches in week one. If a tip stops working, the patch is the first suspect.</div>
  </section>

  <p style="font-size:12.5px;color:var(--dim)">Tips collected from Reddit threads "Tips" (u/CartridgeCrusader23) and "The Game is not as hard as it seems" (u/ColeMidnight) and their comment sections on r/DefiladeRTS, 12 Dec 2026, plus the official Steam description.</p>

""" + more([
    ("/how-to-play/", "How to play", "The full step-by-step opening."),
    ("/units/", "Units & buildings", "Every named unit and structure."),
    ("/release-date/", "Release info", "Date, price, demo, platforms."),
]) + """
</div>
"""

tips_html = page(
    "tips",
    "Defilade Tips — 28 Tricks From Week One (Early Access)",
    "Defilade tips for new players: difficulty, opening moves, trench defence, medics, drones, artillery and the mistakes to avoid.",
    tips_body, active="c2",
)

# ===========================================================================
# UNITS
# ===========================================================================
units_body = """
<div class="wrap">
""" + crumbs("Units") + """
  <div class="pagehead">
    <h1>Defilade Units &amp; Buildings</h1>
    <p class="lede">Every squad, vehicle, emplacement and building that has been named by the developer or by players in week one. The Early Access roster is not final and the in-game tooltips are the authority — this page is the map, not the law.</p>
  </div>

  <div class="note"><b>How to read the source tags.</b> <span class="src">Steam</span> = named or described on the official Steam store page. <span class="src">Community</span> = named by players on r/DefiladeRTS in week one; the official name may differ. Numbers are deliberately not listed — Early Access balance moves.</div>

  <div class="note"><b>Latest balance — v0.1.250 (18 Dec 2026).</b> Tanks: ~20% stronger (3 front shells or 4 rockets to destroy), main gun range +10% (115 m at infantry, 264 m at vehicles) and a stronger hull machine gun. BMP &amp; Bradley: range +20% (cannon 115 m; missile 216 m, 194 m in skirmish); a tank shell destroys a BMP-3, the Bradley still takes 2. Mortars: range doubled to 250 m in every mode except FRONTLINES. v0.1.261, the Christmas update (25 Dec), v0.1.275 and v0.1.277 (26 Dec, fixes only) added no stat changes — they brought back tank Direct Fire, much faster big battles, new map generation, pull-down refunds and a new AI commander. Full log in the <a href="/#patch-notes">patch notes</a>.</div>

  <section class="blk">
    <h2><span class="idx">01</span>Infantry and squads</h2>
    <table>
      <thead><tr><th>Unit</th><th>Role</th><th>Notes</th><th>Source</th></tr></thead>
      <tbody>
        <tr><td><b>Rifle squad</b></td><td>Assault / capture</td><td>Trained at the barracks. Takes points and pushes buildings; players send them in waves behind the trench line.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>AT squad</b></td><td>Anti-armour</td><td>Intercepts diggers and vehicles; also shoots down helicopters. Keep it in cover on the intercept path.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Machine gunner</b></td><td>Line defence</td><td>Cheap, quick to produce; mans outposts, bunkers and trenches.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>RPG unit</b></td><td>Anti-vehicle</td><td>Man the trench line instead of full squads. Rebels can stack RPG and AA units on any vehicle.</td><td><span class="src">Steam + Community</span></td></tr>
        <tr><td><b>Sniper team</b></td><td>Long range</td><td>Deadly from a high, safe building.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Special forces</b></td><td>Elite infantry</td><td>Mentioned when players talk about healing squads at the tent — worth keeping alive.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Medic</b></td><td>Support</td><td>Carries a stretcher (official); if one medic is killed the other drags the casualty; a failed rescue draws a rope throw from another soldier. Three at a medic station keeps a squad in the fight.</td><td><span class="src">Steam + Community</span></td></tr>
        <tr><td><b>Drone operator / pilot</b></td><td>Recon / strike</td><td>Flies drones (FPV); right-click to fly manually, Esc for expanded controls.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Observer</b></td><td>Targeting</td><td>Goes into outposts with mortars and gunners.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Runner</b></td><td>Support</td><td>Listed among outpost garrison options by players.</td><td><span class="src">Community</span></td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Vehicles</h2>
    <table>
      <thead><tr><th>Unit</th><th>Role</th><th>Notes</th><th>Source</th></tr></thead>
      <tbody>
        <tr><td><b>Digger (excavator)</b></td><td>Engineering</td><td>Builds FOBs, outposts, trenches and structures. Faster than infantry across the map.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Supply lorry / truck</b></td><td>Logistics</td><td>Buys early and often; keeps construction and the FOB economy moving.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Tank</b></td><td>Heavy armour</td><td>First one behind the village, out of sight, to ambush the AI's first armoured push. <b>v0.1.250:</b> ~20% stronger — 3 front shells or 4 rockets to destroy; main gun +10% range (115 m at infantry, 264 m at vehicles); stronger hull MG.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>IFV / APC (BMP, Bradley)</b></td><td>Mechanised</td><td>AI sends BMPs and vehicles into the counter-attack; players also run Bradleys/IFVs to escort the digger. <b>v0.1.250:</b> BMP/Bradley range +20% (cannon 115 m; missile 216 m, 194 m in skirmish); a tank shell kills a BMP-3, the Bradley takes 2.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>AA vehicle</b></td><td>Anti-air</td><td>Shoots down drones (official Rebels can mount AA units on vehicles too).</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Ammo vehicle</b></td><td>Resupply</td><td>Keep it away from buildings your troops occupy — it explodes.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Ambulance</b></td><td>Medical</td><td>Pairs with the medical tent.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Helicopter</b></td><td>Air support</td><td>Mentioned in community advice — AT squads can shoot them down.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>KA-52 attack helicopter</b></td><td>Attack helicopter (East)</td><td>Added 16 Dec 2026 in v0.1.246: joins the East, bought at the helipad. AT squads can shoot it down.</td><td><span class="src">Steam patch note</span></td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Buildings, fortifications and weapons</h2>
    <table>
      <thead><tr><th>Structure</th><th>Role</th><th>Notes</th><th>Source</th></tr></thead>
      <tbody>
        <tr><td><b>FOB</b></td><td>Base &amp; economy</td><td>Generates money; upgrade it to unlock artillery. Anchors the trench line.</td><td><span class="src">Steam + Community</span></td></tr>
        <tr><td><b>Outpost</b></td><td>Forward base</td><td>Pushes your line toward the capture points; garrisoned with gunner, medics, RPG, mortar, observer, drones.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Barracks</b></td><td>Production</td><td>Trains rifle and AT squads.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Trench line</b></td><td>Fortification</td><td>Complex trench systems you build freely (official); connect outposts and FOB.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Bunker / trench bunker</b></td><td>Cover</td><td>Troops automatically hide inside when artillery hits.</td><td><span class="src">Steam + Community</span></td></tr>
        <tr><td><b>Tunnel network</b></td><td>Mobility</td><td>Official: tunnel systems feature; Rebels can dig advanced tunnel networks for guerrilla warfare.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Mines</b></td><td>Area denial</td><td>Listed among the official trench defences.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Barbed wire</b></td><td>Area denial</td><td>Official trench defence.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Tank traps</b></td><td>Anti-vehicle</td><td>Official trench defence.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Machine gun nest</b></td><td>Emplacement</td><td>Official trench defence.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Netting</b></td><td>Anti-drone</td><td>Official: protects positions from FPV drone strikes.</td><td><span class="src">Steam</span></td></tr>
        <tr><td><b>Mortar</b></td><td>Indirect fire</td><td>Garrison option for outposts. <b>v0.1.250:</b> range doubled to 250 m in every mode except FRONTLINES.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Howitzer / artillery</b></td><td>Indirect fire</td><td>Unlocked through the FOB; counter-battery and airburst shells.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>Medical tent / medic station</b></td><td>Healing</td><td>Right-click with a squad to heal and replenish.</td><td><span class="src">Community</span></td></tr>
        <tr><td><b>IED &amp; land drone</b></td><td>Rebel explosive</td><td>Official: Rebels plant IEDs and use land drones that explode.</td><td><span class="src">Steam</span></td></tr>
      </tbody>
    </table>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>How the AI soldiers fight</h2>
    <p>This is the part the developer leads with: the infantry think and plan. Almost every object on the map — vehicles, standing or blown-off trees — is used as cover. They heal, plan rescues, garrison buildings and rooftops, fight in tunnel systems, and execute real-world drill-simulation tactics. Medics use stretchers; if a medic goes down the other medic drags the casualty, and if a rescuer is shot another soldier throws him a rope.</p>
    <p>You can let them pick the drill with <b>Auto Decision Mode</b>, or switch it off and give the order yourself when speed matters.</p>
  </section>

""" + more([
    ("/how-to-play/", "How to play", "Put these units to work."),
    ("/tips/", "Tips", "28 week-one lessons."),
    ("/factions/", "Factions", "Rebel improvised gear explained."),
]) + """
</div>
"""

units_html = page(
    "units",
    "Defilade Units & Buildings — Full List (Early Access)",
    "All Defilade units and buildings named so far: rifle and AT squads, machine gunners, medics, tanks, IFVs, digger, FOB and more.",
    units_body, active="c3",
)

# ===========================================================================
# FACTIONS
# ===========================================================================
fac_body = """
<div class="wrap">
""" + crumbs("Factions") + """
  <div class="pagehead">
    <h1>Defilade Factions — West, East and Rebels</h1>
    <p class="lede">Defilade has three factions. The official store page describes the setting — advanced trench warfare, urban combat, desert plains — and gives the Rebels the most detail. Here is what is actually confirmed, and what is still blank.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>The three at a glance</h2>
    <table>
      <thead><tr><th>Faction</th><th>What is confirmed</th><th>Status</th></tr></thead>
      <tbody>
        <tr><td><b>West</b></td><td>Named on the Steam page as one of the three factions; the game is set in the modern day with trench, urban and desert fighting.</td><td><span class="src">Official name only</span></td></tr>
        <tr><td><b>East</b></td><td>Same — one of the three factions in the store description.</td><td><span class="src">Official name only</span></td></tr>
        <tr><td><b>Rebels</b></td><td>The wild card. Improvised real-world weaponry; advanced tunnel networks; guerrilla warfare; IEDs; exploding land drones; can stack RPG and anti-air units on any vehicle and they shoot at everything.</td><td><span class="src">Official detail</span></td></tr>
      </tbody>
    </table>
    <div class="note"><b>No invented detail.</b> RBGames has not published full faction rosters yet — this site does not fill the gaps with guesses. As the Early Access build gets patched and the developer posts more, this page gets updated.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>The Rebels — the wild card</h2>
    <p>From the official description, the Rebel faction plays like an irregular force:</p>
    <ul>
      <li><b>Improvised weaponry</b> that you could find in real-life situations.</li>
      <li><b>Tunnel networks</b> — they dig advanced tunnels to move and strike.</li>
      <li><b>Guerrilla warfare</b> against conventional opponents.</li>
      <li><b>IEDs</b> planted on the battlefield.</li>
      <li><b>Exploding land drones</b>.</li>
      <li><b>Stack RPG and AA units on any vehicle</b> — and they will shoot at everything.</li>
    </ul>
    <p>That makes the Rebels the faction to pick if you like ambushes, tunnels and turning civilian or captured vehicles into gun trucks.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>What we know about West and East</h2>
    <p>So far the official page only names them. Community play is happening across the three; the match-ups that players keep describing are conventional forces against the AI on skirmish maps, with trench lines, outposts and armour. <b>Any "best faction" claim today is guesswork.</b> The Early Access build has had balance patches in week one already.</p>
    <p>If you are new and just want a first win: pick a conventional side (West/East), follow the <a href="/how-to-play/">opening</a>, and leave the Rebels until you have the basics — the rebel kit rewards map knowledge and micro.</p>
  </section>

""" + more([
    ("/units/", "Units & buildings", "Everything named so far, with sources."),
    ("/how-to-play/", "How to play", "The first five minutes."),
    ("/release-date/", "Release info", "Date, price, platforms."),
]) + """
</div>
"""

fac_html = page(
    "factions",
    "Defilade Factions — West, East & Rebels (What's Known)",
    "Defilade factions guide: West, East and Rebels — confirmed details from the official Steam page, the Rebel tunnel and IED playstyle, and what is still unknown.",
    fac_body, active="c4",
)

# ===========================================================================
# RELEASE DATE
# ===========================================================================
rel_body = """
<div class="wrap">
""" + crumbs("Release") + """
  <div class="pagehead">
    <h1>Defilade Release Date, Price &amp; Platforms</h1>
    <p class="lede">Defilade is out now in Early Access on Steam. Here is the exact release date, the price, the platforms, the languages, the demo situation and how the first week went — checked 27 December 2026.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Fact sheet</h2>
    <table>
      <tbody>
        <tr><td><b>Release date</b></td><td>15 December 2026 (Early Access)</td></tr>
        <tr><td><b>Price</b></td><td>$19.00 USD on Steam</td></tr>
        <tr><td><b>Platforms</b></td><td>Windows, macOS (Steam)</td></tr>
        <tr><td><b>Developer / publisher</b></td><td>RBGames</td></tr>
        <tr><td><b>Genre</b></td><td>Strategy — modern-day real-time strategy</td></tr>
        <tr><td><b>Languages</b></td><td>English, Simplified Chinese (both with full audio)</td></tr>
        <tr><td><b>Modes</b></td><td>Single-player · Multi-player · PvP · Online PvP · Co-op · Online Co-op · Family Sharing</td></tr>
        <tr><td><b>Factions</b></td><td>West, East, Rebels</td></tr>
        <tr><td><b>Steam App ID</b></td><td>5246700</td></tr>
        <tr><td><b>Demo app</b></td><td>5592220 — decommissioned 19 Dec 2026 (no longer available)</td></tr>
        <tr><td><b>User reviews</b></td><td>5,162 Steam user reviews listed when checked on 21 Dec 2026 (all-language total)</td></tr>
      </tbody>
    </table>
    <div class="btnrow">
      <a class="btn" href="https://store.steampowered.com/app/5246700/Defilade/" rel="nofollow noopener" target="_blank">View Defilade on Steam →</a>
      <a class="btn alt" href="/how-to-play/">Read: how to play</a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Is there a Defilade demo?</h2>
    <p>No — the separate demo app (5592220) that was playable before launch was officially <b>decommissioned on 19 December 2026</b>. RBGames said it had become too outdated and was no longer a true representation of the Early Access build. The full game is $19 on Steam.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>How the launch week went</h2>
    <ul>
      <li><b>It opened very hot on Steam</b> — Defilade is sitting in the top of Steam's US top-sellers list in its first day.</li>
      <li><b>5,162 Steam user reviews</b> by 21 December 2026 — up from 3,414 on 18 December and 1,158 on 16 December.</li>
      <li><b>Patches keep coming:</b> ten updates shipped by 26 December — through v0.1.261 (tank Direct Fire, drawn reverse paths, Rebel tunnel barracks), the Christmas speed update, v0.1.275 (GAMBIT AI commander) and v0.1.277 (26 Dec, fixes: zoom keys, tunnel-barracks selection, Ctrl groups in saves, ATGM auto-fire). Balance keeps moving; see the <a href="/#patch-notes">patch notes</a>.</li>
      <li><b>Community activity:</b> an active r/DefiladeRTS subreddit with tips threads, and several YouTube how-to-play guides within 24 hours of release.</li>
    </ul>
    <p>If you want a quick verdict before buying: read the <a href="/tips/">tips page</a> — it doubles as a list of what the game actually asks of you.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Common questions</h2>
    <details class="faq"><summary>Is Defilade on console?</summary><p>The Steam page lists Windows and macOS only. No console version has been announced on the store page.</p></details>
    <details class="faq"><summary>Is Defilade free-to-play?</summary><p>No — it is a $19.00 paid Early Access game.</p></details>
    <details class="faq"><summary>Does Defilade have Simplified Chinese?</summary><p>Yes: English and Simplified Chinese, both with full audio support.</p></details>
    <details class="faq"><summary>Is there Steam Workshop?</summary><p>Not as of 18 December 2026 — see the <a href="/mods/">mods page</a>.</p></details>
  </section>

""" + more([
    ("/how-to-play/", "How to play", "First five minutes, step by step."),
    ("/tips/", "Tips", "28 tricks from week one."),
    ("/mods/", "Mods", "Workshop status and what exists."),
]) + """
</div>
"""

rel_html = page(
    "release-date",
    "Defilade Release Date, Price, Platforms & Demo (Dec 2026)",
    "Defilade is out now in Early Access: released 15 Dec 2026, $19 on Steam, Windows and macOS, English and Chinese audio, reviews, patches and save games.",
    rel_body, active="c5",
)

# ===========================================================================
# MODS
# ===========================================================================
mods_body = """
<div class="wrap">
""" + crumbs("Mods") + """
  <div class="pagehead">
    <h1>Defilade Mods — Workshop Support &amp; What Exists</h1>
    <p class="lede">Short answer: as of 18 December 2026 there is no official mod support on Steam — no Workshop, no mod tools, no verified mods. Here is exactly what we checked and where to watch.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>What we checked</h2>
    <table>
      <thead><tr><th>Check</th><th>Result (16 Dec 2026)</th></tr></thead>
      <tbody>
        <tr><td><b>Steam Workshop</b></td><td>Not listed on the store page; the store's category list has no Workshop entry, and the app's Workshop data field is empty.</td></tr>
        <tr><td><b>Store categories listed</b></td><td>Single-player, Multi-player, PvP, Online PvP, Co-op, Online Co-op, Family Sharing — no mod/Workshop category.</td></tr>
        <tr><td><b>Mod tools / SDK</b></td><td>Not mentioned in the official description. The developer link on the store page goes to Patreon.</td></tr>
        <tr><td><b>Player-made mods</b></td><td>None verified. "defilade mods" is a rising search — treat any download site claiming otherwise as suspect.</td></tr>
      </tbody>
    </table>
    <div class="note"><b>Safety note:</b> the game is in Early Access and a paid Steam title — do not download "mods" from random sites or run unknown executables. If official Workshop support appears, it will show on the Steam store page first.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Why people are searching for mods</h2>
    <p>The top rising queries around Defilade are <b>defilade demo</b>, <b>defilade release date</b>, <b>defilade reddit</b> and <b>defilade mods</b>. Part of the "mods" demand is probably players looking for the usual early-access upgrades — graphics tweaks, larger battles, unit tweaks — before any of that exists. Right now the only legitimate changes come through the developer's own patches.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>What to watch</h2>
    <ul>
      <li><b>The Steam store page's Workshop tab</b> will appear first if modding is added to Early Access.</li>
      <li><b>Steam community / announcements</b> from RBGames — patch notes have already changed AI behaviour in week one.</li>
      <li><b>The developer's Patreon</b> (linked from the Steam page) for dev updates that may mention modding plans.</li>
      <li><b>r/DefiladeRTS</b> — if the developer opens modding, the community will be discussing it there first.</li>
    </ul>
    <p>In the meantime, if you want more out of the game: read the <a href="/tips/">tips</a> and the <a href="/how-to-play/">beginner guide</a>.</p>
  </section>

""" + more([
    ("/release-date/", "Release info", "Date, price, platforms, demo."),
    ("/tips/", "Tips", "28 week-one lessons."),
    ("/units/", "Units & buildings", "What you are modding, first."),
]) + """
</div>
"""

mods_html = page(
    "mods",
    "Defilade Mods — Steam Workshop Support & What Exists",
    "Does Defilade have mods? As of 18 December 2026: no Steam Workshop, no mod tools, no verified mods. What we checked and where to watch.",
    mods_body, active="c6",
)

# ===========================================================================
# WRITE FILES
# ===========================================================================
pages = {
    "": home,
    "how-to-play": howto_html,
    "tips": tips_html,
    "units": units_html,
    "factions": fac_html,
    "release-date": rel_html,
    "mods": mods_html,
}

for slug, content in pages.items():
    if slug == "":
        content = content.replace(
            '<link rel="canonical"',
            '<meta name="google-site-verification" content="LRTWnyP-r-KyPCvdI5odzV0N4TjOH0VV7CWzH84ohv0" />\n<link rel="canonical"',
            1,
        )
    d = ROOT if slug == "" else os.path.join(ROOT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", (slug or "/"), len(content))

_LEMAIL = "a395632882@gmail.com"
_LUPD = "16 December 2026"

_about = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Defilade Field Manual</a> / About</nav>
  <h1>About Defilade Field Manual</h1>
  <p class="updated">Last updated: """ + _LUPD + """</p>
  <p><b>Defilade Field Manual</b> is an unofficial fan guide to <b>Defilade</b>, the modern-day real-time strategy game from RBGames, released in Early Access on Steam on 15 December 2026 (Windows and macOS, $19).</p>
  <h2>What is on the site</h2>
  <ul>
    <li>How to play — the opening five minutes and the units you use first.</li>
    <li>28 tips from the first week of community play.</li>
    <li>Units and buildings — every squad, vehicle and structure named so far, with source tags.</li>
    <li>Factions — West, East and Rebels, with confirmed details only.</li>
    <li>Release date, price, platforms, languages, the demo and the first-week review count.</li>
    <li>Mod status — what exists today (no Steam Workshop as of 16 Dec 2026).</li>
  </ul>
  <h2>Where the information comes from</h2>
  <p>The game's Steam store page and public appdetails data (app 5246700), the official Steam description, and community threads on r/DefiladeRTS from the first week. Screenshots are taken from the game's Steam page, belong to RBGames, and are shown via Steam's public CDN. Early Access games change: content is a snapshot of 16 December 2026 and may lag behind patches.</p>
  <h2>Who runs this site</h2>
  <p>An independent fan project. Not affiliated with, sponsored by or endorsed by RBGames, Valve or Steam. Defilade and all related names and images belong to their respective owners.</p>
</div>"""

_contact = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Defilade Field Manual</a> / Contact</nav>
  <h1>Contact</h1>
  <p class="updated">Last updated: """ + _LUPD + """</p>
  <p>Email is the best way to reach the site:</p>
  <div class="box"><b>Email:</b> <a href="mailto:""" + _LEMAIL + """">""" + _LEMAIL + """</a></div>
  <h2>Corrections</h2>
  <p>If a mechanic, unit or figure is wrong or out of date after a patch, send the page URL, what should change, and a public source. Corrections with a source are handled first.</p>
  <h2>Copyright and removal requests</h2>
  <p>Screenshots on this site are taken from Defilade's Steam store page and belong to RBGames. Rights holders can email the address above with the URL and a short request, and it will be handled promptly.</p>
  <h2>Game support</h2>
  <p>This is a fan site and cannot help with purchases, refunds, bugs or account issues. For those, use Steam support or RBGames' official channels.</p>
</div>"""

_privacy = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Defilade Field Manual</a> / Privacy Policy</nav>
  <h1>Privacy Policy</h1>
  <p class="updated">Last updated: """ + _LUPD + """</p>
  <p>This Privacy Policy explains how information is handled when you use Defilade Field Manual at <a href=\"""" + BASE + """/\">""" + BASE.replace("https://", "") + """</a> (the "Site"). By using the Site you agree to this policy.</p>
  <h2>1. What we collect</h2>
  <p><b>We do not require an account and do not ask for your name or email address.</b> Reading pages, following links and searching the site all happen in your browser. Our hosting provider (Cloudflare) processes standard technical data such as IP address, browser user agent, requested URL and timestamp in server logs for security, abuse prevention and aggregate traffic measurement.</p>
  <h2>2. Cookies</h2>
  <p>We do not set first-party cookies for accounts, analytics or tracking. Cloudflare may set strictly necessary security cookies to keep the Site safe.</p>
  <p>We also use Cloudflare Web Analytics, a cookieless measurement service that does not set cookies or collect personal identifiers; it reports aggregate visits, page views and performance.</p>
  <h2>3. Advertising (Google AdSense and partners)</h2>
  <p>The Site is free to use and may be supported by advertising. Third-party vendors, including <b>Google</b>, use cookies to serve ads based on a user's prior visits to this website or other websites.</p>
  <ul>
    <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this Site and/or other sites on the Internet.</li>
    <li>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google Ads Settings</a>.</li>
    <li>You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a> or <a href="https://www.youronlinechoices.eu/" rel="nofollow noopener" target="_blank">youronlinechoices.eu</a> (EEA).</li>
    <li>Where required by law (EEA/UK), a consent prompt is shown before non-essential cookies are used; you can change your choice at any time.</li>
  </ul>
  <h2>4. Links to other sites</h2>
  <p>The Site links to Steam, Reddit and other third parties. We are not responsible for their content or privacy practices; their own policies apply.</p>
  <h2>5. Your rights</h2>
  <p>Depending on where you live, you may have rights to access, correct or delete personal data held about you (for example under GDPR or the CCPA). We do not sell personal information. We hold no accounts or profiles; to make a request email <a href="mailto:""" + _LEMAIL + """">""" + _LEMAIL + """</a>.</p>
  <h2>6. Children</h2>
  <p>The Site is a general-audience information resource and is not directed at children under 13 (or under 16 in the EEA/UK). We do not knowingly collect personal information from children.</p>
  <h2>7. Changes to this policy</h2>
  <p>We may update this policy; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>8. Contact</h2>
  <p>Questions about this policy: <a href="mailto:""" + _LEMAIL + """">""" + _LEMAIL + """</a>.</p>
</div>"""

_terms = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Defilade Field Manual</a> / Terms</nav>
  <h1>Terms of Use</h1>
  <p class="updated">Last updated: 17 December 2026</p>
  <h2>1. Acceptance</h2>
  <p>By using Defilade Field Manual (the "Site") you agree to these Terms. If you do not agree, do not use the Site.</p>
  <h2>2. Independent fan site</h2>
  <p>The Site is an unofficial fan guide to Defilade (RBGames). It is not affiliated with, sponsored by or endorsed by RBGames, Valve or Steam. Defilade and related names, images and screenshots remain the property of their respective owners and are shown for commentary and information.</p>
  <h2>3. Early Access information, no warranty</h2>
  <p>The game is in Early Access: mechanics, numbers, balance and the unit roster change with patches, and pages reflect the date shown. The Site is provided "as is" without warranties of any kind. Verify in-game before making decisions.</p>
  <h2>4. Acceptable use</h2>
  <ul>
    <li>You may use the Site for personal reference and link to its pages.</li>
    <li>You may not scrape it at scale, overload it, or attempt to disrupt it.</li>
    <li>You may not present the Site as an official RBGames or Steam resource.</li>
  </ul>
  <h2>5. Third-party links and advertising</h2>
  <p>The Site links to third-party sites (including Steam and Reddit) and may display third-party advertising. We are not responsible for third-party content or privacy practices. See the <a href="/privacy-policy/">Privacy Policy</a>.</p>
  <h2>6. Intellectual property</h2>
  <p>The Site design, layout and original text belong to the site operator. Third-party names, marks and game images belong to their owners. You may quote short excerpts with a link back.</p>
  <h2>7. Limitation of liability</h2>
  <p>To the fullest extent permitted by law, the site operator is not liable for any loss or damage arising from use of, or reliance on, the Site.</p>
  <h2>8. Changes</h2>
  <p>We may update these Terms; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>9. Contact</h2>
  <p>Questions about these Terms: <a href="mailto:a395632882@gmail.com">a395632882@gmail.com</a>. See also <a href="/about/">About</a> · <a href="/privacy-policy/">Privacy Policy</a>.</p>
</div>"""
_legal = [
    ("about", "About — Defilade Field Manual", "About Defilade Field Manual: an unofficial fan guide to Defilade (RBGames, Early Access Dec 2026), its sources and disclaimer.", _about),
    ("contact", "Contact — Defilade Field Manual", "Contact Defilade Field Manual: corrections, copyright requests and everything else.", _contact),
    ("privacy-policy", "Privacy Policy — Defilade Field Manual", "Privacy Policy for Defilade Field Manual: no accounts, server logs and Google advertising disclosures.", _privacy),    ("terms", "Terms of Use — Defilade Field Manual", "Terms of Use for Defilade Field Manual: an independent fan site, Early Access information only, acceptable use and limitation of liability.", _terms),
]
for _slug, _t, _d, _b in _legal:
    _h = page(_slug, _t, _d, _b, active="")
    _dd = os.path.join(ROOT, _slug)
    os.makedirs(_dd, exist_ok=True)
    with open(os.path.join(_dd, "index.html"), "w", encoding="utf-8") as _f:
        _f.write(_h)
    print("wrote legal", _slug)

with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\n# AI search and assistant crawlers are welcome\nUser-agent: GPTBot\nUser-agent: OAI-SearchBot\nUser-agent: ChatGPT-User\nUser-agent: ClaudeBot\nUser-agent: Claude-SearchBot\nUser-agent: PerplexityBot\nUser-agent: Google-Extended\nUser-agent: Applebot-Extended\nUser-agent: CCBot\nUser-agent: meta-externalagent\nUser-agent: Bytespider\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)

LAST_MOD = "2026-12-27"  # date the visible content was last changed
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '  <url><loc>%s/</loc><lastmod>%s</lastmod></url>' % (BASE, LAST_MOD)]
for s in ["how-to-play", "tips", "units", "factions", "release-date", "mods"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>%s</lastmod></url>' % (BASE, s, LAST_MOD))
for s in ["about", "contact", "privacy-policy", "terms"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>%s</lastmod></url>' % (BASE, s, LAST_MOD))
sm.append('</urlset>')
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm) + "\n")

with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
    f.write("""# defilade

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
- When patching, update the date line (“Updated 18 Dec 2026”) and the review count.
""")
print("done")


# ================= GEO block (added 2026-12-22) =================
# Injects FAQPage / WebSite JSON-LD into every generated page and writes llms.txt.
# Runs on every `python build.py`, so structured data and llms.txt never go stale.
import glob, html, json, re

SITE_GEO = {
    "name": "Defilade Field Manual",
    "tagline": "Unofficial field manual for Defilade, a modern-day real-time strategy game from RBGames where every soldier uses cover on its own: how to play, tips, units, factions, release date and mods.",
    "facts": [
        "Defilade launched in Steam Early Access on 15 December 2026 at $19.00 for Windows and macOS.",
        "Developer: RBGames. Three factions: West, East and Rebels. Full audio in English and Simplified Chinese.",
        "Core mechanic: a smart AI soldier system - soldiers take cover on their own instead of being click-positioned.",
        "Steam user reviews: 5,162 as of 21 December 2026 (6 days after launch).",
        "Ten updates by 26 December 2026: v0.1.256 (20 Dec) added saved games; v0.1.261 (21 Dec) brought back tank Direct Fire, drawn reverse paths and a Rebel tunnel barracks; the Christmas update (25 Dec) made big battles much faster, added Realistic Autumn V2 maps and pull-down refunds; v0.1.275 (25 Dec) added the GAMBIT AI commander; v0.1.277 (26 Dec) is a fixes patch (zoom with + and - keys, tunnel-barracks selection, Ctrl groups saved, ATGM teams fire on their own). Infantry mode is coming to single player. The standalone demo was decommissioned on 19 December 2026.",
    ],
    "note": "Independent fan guide, not affiliated with RBGames or Steam. Early Access means units, prices and balance change between patches.",
}


def _geo_strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def _geo_faq_items(html_text):
    items = []
    for m in re.finditer(r'<details class="faq">\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    for m in re.finditer(r'<div class="faq"[^>]*>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>\s*</div>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return items


_geo_pages = []
for _f in sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)):
    _rel = os.path.relpath(_f, ROOT).replace("\\", "/")
    if _rel.startswith("archive/") or _rel.startswith("_") or _rel.startswith("."):
        continue
    _h = open(_f, encoding="utf-8").read()
    _slug = "" if _rel == "index.html" else _rel[:-len("/index.html")]
    _t = re.search(r"<title>(.*?)</title>", _h, re.S)
    _d = re.search(r'<meta name="description" content="(.*?)">', _h, re.S)
    _title = html.unescape(_t.group(1)).strip() if _t else _slug
    _desc = html.unescape(_d.group(1)).strip() if _d else ""
    _geo_pages.append((_slug, _title, _desc))
    if "application/ld+json" in _h:
        continue
    _blocks = []
    if _slug == "":
        _blocks.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_GEO["name"],
                        "url": BASE + "/", "description": _desc, "inLanguage": "en"})
    _faqs = _geo_faq_items(_h)
    if _faqs:
        _blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": _faqs})
    if _blocks:
        _ld = "\n".join('<script type="application/ld+json">%s</script>'
                        % json.dumps(b, ensure_ascii=False).replace("</", "<\\/") for b in _blocks)
        _h = _h.replace("</head>", _ld + "\n</head>", 1)
        open(_f, "w", encoding="utf-8", newline="\n").write(_h)

# ---- llms.txt ----
_ll = ["# " + SITE_GEO["name"], "", "> " + SITE_GEO["tagline"], "", "Key facts:", ""]
_ll += ["- " + x for x in SITE_GEO["facts"]]
_ll += ["", "## Pages", ""]
for _slug, _title, _desc in _geo_pages:
    _url = BASE + ("/" if _slug == "" else "/%s/" % _slug)
    _ll.append("- [%s](%s): %s" % (_title, _url, _desc))
_ll += ["", "## Notes", "",
        "- " + SITE_GEO["note"],
        "- Every page carries FAQPage JSON-LD mirrored from its visible FAQ; the home page also carries WebSite JSON-LD.",
        "- Rebuild: python build.py regenerates pages, sitemap.xml, JSON-LD and this llms.txt."]
with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n") as _lf:
    _lf.write("\n".join(_ll) + "\n")
print("GEO: JSON-LD injected, llms.txt written (%d pages)" % len(_geo_pages))
