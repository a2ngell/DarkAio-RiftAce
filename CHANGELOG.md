[← DarkAio RiftAce](README.md)

# Release history

## Champion 1.9.49 · Awareness 1.2.5　/　18 Dec 2026

- 🟠 **[Katarina](champions/Katarina.md)** · Known issue — Katarina is currently not playable. An update is planned.
- 🔴 **[Ezreal](champions/Ezreal.md)** · Updated — Defensive E now checks whether a nearby enemy is targeting you or closing in. It also considers facing, attack reach, and health. An enemy attacking someone else no longer triggers a blink by proximity alone.
- 🔧 **[Ezreal](champions/Ezreal.md)** · Fixed — Automatic R and the “Killable with R” label include your W mark only if it will still be active when R lands.
- 🟠 **[Ezreal](champions/Ezreal.md)** · Known issue — A basic attack from a stationary enemy can go undetected. Defensive E may also react late just after a dash.
- 🟠 **[Ezreal](champions/Ezreal.md)** · Known issue — The R label can appear on enemies still active after death, even though automatic R skips them.

## Champion 1.9.48 · Awareness 1.2.5　/　18 Dec 2026

- 🔴 **[Draven](champions/Draven.md)** · Updated — The R indicator accounts for minions hit on the first pass and the execute threshold from Adoration stacks.
- 🟠 **[Draven](champions/Draven.md)** · Known issue — A minion beside the target can be counted as an earlier hit. The R label may disappear when damage is close to lethal.

## Champion 1.9.47 · Awareness 1.2.5　/　18 Dec 2026

- 🔴 **[Awareness](Awareness.md)** · Updated — Hunter Eye now sits closer to the target’s feet. Its center is transparent, and the outline stays visible longer at the edge of the screen.
- 🟢 **[Draven](champions/Draven.md)** · Added — Each axe has its own estimated landing countdown starting at 1.21 seconds.
- 🔧 **[Draven](champions/Draven.md)** · Fixed — During combos and poke, E can now repel stationary melee enemies within 250 units.
- 🟠 **[Draven](champions/Draven.md)** · Known issue — Outside combos and poke, E may miss a nearby melee attack if the attack is not recognized.

## Champion 1.9.46 · Awareness 1.2.4　/　18 Dec 2026

- 🟢 **[Draven](champions/Draven.md)** · Added — E can interrupt a channel when there is enough time to hit. It can also intercept an enemy along an incoming dash.
- 🟢 **[Draven](champions/Draven.md)** · Added — “Killable with R” appears when the first pass should deal enough damage.
- 🔴 **[Awareness](Awareness.md)** · Updated — Hunter Eye now displays one large eye beneath the target. The spell row and summoner spells have shifted slightly to the right.
- 🔧 **[Jinx](champions/Jinx.md)** · Fixed — A tap on R is buffered only during attack windup. The R label follows your manual range and hit chance settings.

## Champion 1.9.45 · Awareness 1.2.3　/　18 Dec 2026

- 🔧 **[Draven](champions/Draven.md)** · Fixed — Two axes landing close together are tracked separately. Unconfirmed markers from other players are filtered out.
- 🔧 **[Draven](champions/Draven.md)** · Fixed — The anti-dash setting no longer blocks lethal E casts. Enemies with spell shields no longer count toward the group R threshold.

## Champion 1.9.44 · Awareness 1.2.3　/　18 Dec 2026

- 🔴 **[Jinx](champions/Jinx.md)** · Updated — Manual R now has separate range and hit chance settings. W skips enemies protected by spell shields.
- 🔧 **[Brand](champions/Brand.md)** · Fixed — Spells and R bounce calculations now skip enemies with magic immunity.
- 🔧 **[Katarina](champions/Katarina.md)** · Fixed — Target selection now excludes enemies with magic immunity.
- 🔧 **[Diana](champions/Diana.md)** · Fixed — E now checks immunity on intermediate targets used to reach another enemy.
- 🔴 **[Draven](champions/Draven.md)** · Updated — Axe tracking recognizes more landing markers. E can catch an enemy before a dash takes them behind you.
- 🔧 **[Awareness](Awareness.md)** · Fixed — Reduced the gap in the enemy sidebar and aligned summoner spell icons with the health bar.

## Champion 1.9.43 · Awareness 1.2.2　/　17 Dec 2026

- 🟢 **[Jinx](champions/Jinx.md)** · Added — Added manual R, a lethal damage label, and a safeguard that holds R when other damage is expected to kill the target first.
- 🔴 **[Jinx](champions/Jinx.md)** · Updated — Reduced repeated checks when farming large minion waves.
- 🟢 **[Draven](champions/Draven.md)** · Added — Hold T to aim R manually. The shot checks for another enemy champion in its path.
- 🟢 **[Awareness](Awareness.md)** · Added — Added Hunter Eye and moved summoner spell icons to the right of the health bar.

## Champion 1.9.42 · Awareness 1.2.1　/　17 Dec 2026

- 🔧 **[Draven](champions/Draven.md)** · Fixed — Axe tracking recognizes more markers and clears vanished ones. E is less likely to fire at enemies moving away.
- 🔴 **[Ezreal](champions/Ezreal.md)** · Updated — Reduced repeated minion and projectile checks while farming with V.

## Champion 1.9.41 · Awareness 1.2.1　/　17 Dec 2026

- 🔧 **[Jinx](champions/Jinx.md)** · Fixed — Traps are saved when the target has a spell shield or immunity.
- 🔧 **[Ezreal](champions/Ezreal.md)** · Fixed — Large waves are scanned in rotation so minions at the end of the list also get checked.
- 🔧 **[Awareness](Awareness.md)** · Fixed — Cooldown timers retain a dark background when a spell icon is missing.

## Champion 1.9.40 · Awareness 1.2.0　/　17 Dec 2026

- 🟢 **[Ezreal](champions/Ezreal.md)** · Added — Added an option to hold manual and automatic R when other damage should kill the target before impact.
- 🟢 **[Jinx](champions/Jinx.md)** · Added — Combo E now has separate options for slowed targets and approaching melee enemies.
- 🟢 **[Awareness](Awareness.md)** · Added — Added round spell icons, clock-style cooldowns, and selectable target markers.

## Champion 1.9.39 · Awareness 1.1.22　/　17 Dec 2026

- 🔧 **[Ashe](champions/Ashe.md)** · Fixed — Losing sight of one enemy no longer spends multiple E charges on the same scouting request.
- 🔴 **[Brand](champions/Brand.md)** · Updated — Wave clear now checks other minion groups when the first group is unsuitable.

## Champion 1.9.38 · Awareness 1.1.22　/　17 Dec 2026

- 🟢 **[Brand](champions/Brand.md)** · Added — Added E spread through burning minions and an option for short-range spread through unmarked minions.
- 🔧 **[Blitzcrank](champions/Blitzcrank.md)** · Fixed — Improved hook targeting and last-hit health estimates.

## Champion 1.9.37 · Awareness 1.1.22　/　17 Dec 2026

- 🔴 **[Blitzcrank](champions/Blitzcrank.md)** · Updated — Adjusted minimum hook range and attack follow-up after a pull.

## Champion 1.9.36 · Awareness 1.1.22　/　17 Dec 2026

- 🔴 **[Ashe](champions/Ashe.md)** · Updated — Improved scouting after losing vision and defensive R targeting.

## Champion 1.9.35 · Awareness 1.1.22　/　17 Dec 2026

- 🔴 **[Kindred](champions/Kindred.md)** · Updated — Q favors safer landing spots. Automatic R uses stricter protection checks.
- 🔧 **[Xin Zhao](champions/XinZhao.md)** · Fixed — Disabling Q now also disables its use after attacks.
- 🔴 **[Xayah](champions/Xayah.md)** · Updated — Reduced repeated minion checks during wave clear.
- 🔴 **[Sona](champions/Sona.md)** · Updated — The menu now explains the difference between spell range circles and automatic targeting limits.
- 🔴 **[Riven](champions/Riven.md)** · Updated — Reduced unnecessary health predictions for Q and W while farming.
- 🔧 **[Syndra](champions/Syndra.md)** · Fixed — Automatic stuns respect both Combo E and the existing sphere setting.

## Champion 1.9.34 · Awareness 1.1.22　/　17 Dec 2026

- 🟢 **[Kindred](champions/Kindred.md)** · Added — Kindred joined the Champion package.
- 🔴 **[Draven](champions/Draven.md)** · Updated — Reduced unnecessary scans when axe catching is off.
