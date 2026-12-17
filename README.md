# Night Shift Operator: Retro-Futuristic Mission Patch

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/kertsada-cyber-crime/night-shift-operator-mission-patch/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/kertsada-cyber-crime/night-shift-operator-mission-patch/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

An original high-contrast retro-futuristic mission patch for an autonomous
night-shift AI operator — built for the
[make.fun bounty](https://make.fun/c/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e).

![Night Shift Operator mission patch](entry.png)

## The patch

One mission, one sentence: *the AI operator that keeps the night — watching
the orbit, never sleeping.*

- **Hero emblem:** a retro robot operator — round helmet, antenna with a red
  beacon star, glowing phosphor-yellow visor — ringed by a tilted cyan
  orbit with a small satellite.
- **Patch form:** a double ring — thick cream embroidered border, deep ink-blue
  night sky inside, thin cyan instrument ring.
- **Limited palette:** ink blue `#0B1E3A`, cream `#F2E8C9`, instrument cyan
  `#37C8E8`, poster red `#D63C2F`, phosphor yellow `#F5C542` for the visor.
- **Lettering:** arc text `NIGHT SHIFT` / `OPERATOR` on the cream band, plus
  the shift hours `00:01 – 07:00` — all caps, all spelled correctly, all
  legible at patch size.
- **Print texture:** subtle halftone dots in the sky, mid-century screen-print
  style. No gradients that vanish when shrunk; every key element stays
  readable at ~120 px.

## How it runs

`main.py` is stdlib-only. The artwork is rendered at build time and shipped
as `entry.png`; at grade time the program copies it to `/output/entry.png`:

```sh
python3 -P -s main.py   # writes /output/entry.png (1024x1024, <= 1 MiB)
```

## Files

- `main.py` — stdlib-only entrypoint (copies `entry.png` to `/output/entry.png`)
- `entry.png` — the patch, 1024x1024 PNG
- `README.md` — this file
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
