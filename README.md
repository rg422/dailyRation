# Daily Ration

A dense, no-bake dough that covers a full day of food. **One batch = one day = three 1-cup meals**, with about 920 kcal and 50 g of protein in each.

**[Get the recipe: v1.0.0 release →](https://github.com/rg422/dailyRation/releases/tag/v1.0.0)**

The release page has the ingredients, the method and a detailed nutrition breakdown for each ingredient. For newer versions, see [all releases](https://github.com/rg422/dailyRation/releases).

## Files

| File | What it is |
|---|---|
| [daily-ration-blob.md](daily-ration-blob.md) | The full recipe: method, shelf life, absorption notes and caveats |
| [nutrition-breakdown.md](nutrition-breakdown.md) | Per-ingredient macros, minerals and vitamins against adult targets |
| [nutrition.py](nutrition.py) | The calculator that generates the breakdown |

## Changing the recipe

Edit the amounts or per-100 g values in `nutrition.py`, then regenerate the breakdown. The script writes `nutrition-breakdown.md` itself, as UTF-8:

```sh
python nutrition.py
```

## Notes

- Take a daily multivitamin **with a meal**. The recipe is low in vitamins C, D and K, and its iron and zinc are poorly absorbed. See the Absorption section in the recipe.
- All nutrition numbers are estimates from generic USDA values, so expect about a 10% difference from your batch. This isn't medical advice.
