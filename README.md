# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/benzplay/makefun-black-opium-perfume/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/benzplay/makefun-black-opium-perfume/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A beginner DIY perfume recipe inspired by the publicly known notes of Black Opium (black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar). The program writes the recipe (988 characters) to `/output/entry.txt`.

## Entry

> Black Opium-inspired perfume, 30g batch (15% scent)
> Weigh on a 0.01g scale into a clean glass beaker:
> Vanilla absolute 1.20g
> Coffee CO2 extract (black coffee) 0.75g
> Pear accord oil 0.60g
> Jasmine absolute 0.55g
> Orange blossom absolute 0.45g
> Patchouli essential oil 0.35g
> Cedarwood essential oil (cedar) 0.35g
> Pink pepper essential oil 0.25g
> Perfumer's alcohol (190-proof ethanol) 25.50g
> Mix base to top: patchouli, cedar, vanilla, coffee, jasmine, orange blossom, pear, pink pepper. Warm the beaker in lukewarm water if the vanilla is thick; stir 2 minutes. Add alcohol slowly, stir until clear, pour into a dark glass spray bottle, label and date it.
> Macerate 3 weeks in a cool dark place, shake gently daily for week 1, then weekly. Rest 48 hours before use; the scent softens as coffee and vanilla blend.
> Patch test: spray the inner elbow, wait 24 hours; stop and wash if redness, itching or burning occurs. Flammable: keep from flame, eyes, children and broken skin. External use only.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates that the entry is 1-1000 characters, is not whitespace-only, and contains the required notes, grams, maceration and patch-test keywords before writing it.

## License

MIT. See [LICENSE](LICENSE).
