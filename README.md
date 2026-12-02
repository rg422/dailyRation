# Daily Ration

A dense, no-bake dough that covers a full day of food. **One batch = one day = three 1-cup meals**, with about 920 kcal and 50 g of protein in each. It costs about $5.95 a day.

**[Get the recipe: latest release →](https://github.com/rg422/dailyRation/releases/latest)**

The release page has the ingredients, step-by-step instructions, nutrition with the daily multivitamin, and costs. Earlier versions are under [all releases](https://github.com/rg422/dailyRation/releases).

## Files

| File | What it is |
|---|---|
| [daily-ration-blob.md](daily-ration-blob.md) | The full recipe: ingredients, method, the multivitamin, absorption notes, shelf life, risks of living on it for a month, and caveats |
| [nutrition-breakdown.md](nutrition-breakdown.md) | Per-ingredient macros and minerals, plus recipe + multivitamin totals against adult targets and upper limits |
| [price-analysis.md](price-analysis.md) | Cost per batch at Southern California prices, a comparison with Huel, and where to buy each ingredient |
| [shopping-list.md](shopping-list.md) | What to buy and how much, Go / No-go prices for each item, and what to check on the label |
| [nutrition.py](nutrition.py) | The calculator that generates the nutrition breakdown |

## Changing the recipe

Edit the amounts, the per-100 g values or the multivitamin (`MULTI`) in `nutrition.py`, then regenerate the breakdown. The script writes `nutrition-breakdown.md` itself, as UTF-8:

```sh
python nutrition.py
```

## Notes

- Take a daily multivitamin **with a meal**. The recipe is low in vitamins C, D and K, and its iron and zinc are poorly absorbed. See the Absorption section in the recipe.
- All nutrition numbers are estimates from generic USDA values, so expect about a 10% difference from your batch. Prices are late-2026 estimates. This isn't medical advice.
