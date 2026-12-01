"""Compute the Daily Ration Blob's nutrition from per-ingredient values.

Run:  python nutrition.py   (writes nutrition-breakdown.md)

Values are per 100 g, taken from USDA FoodData Central (SR Legacy) generic
entries where possible. Whey protein and blackstrap molasses vary a lot by
brand, so those two use typical label values. Nonfat dry milk is the US
fortified kind (vitamins A and D added).
"""

# fmt: off
NUTRIENTS = [
    # key,      label,              unit
    ("kcal",    "Calories",         "kcal"),
    ("prot",    "Protein",          "g"),
    ("fat",     "Fat",              "g"),
    ("sat",     "Saturated fat",    "g"),
    ("ala",     "Omega-3 (ALA)",    "g"),
    ("carb",    "Carbs",            "g"),
    ("sugar",   "Sugars",           "g"),
    ("fiber",   "Fiber",            "g"),
    ("k",       "Potassium",        "mg"),
    ("ca",      "Calcium",          "mg"),
    ("mg",      "Magnesium",        "mg"),
    ("phos",    "Phosphorus",       "mg"),
    ("fe",      "Iron",             "mg"),
    ("zn",      "Zinc",             "mg"),
    ("cu",      "Copper",           "mg"),
    ("se",      "Selenium",         "µg"),
    ("na",      "Sodium",           "mg"),
    ("b1",      "Thiamin (B1)",     "mg"),
    ("b2",      "Riboflavin (B2)",  "mg"),
    ("b3",      "Niacin (B3)",      "mg"),
    ("b6",      "Vitamin B6",       "mg"),
    ("fol",     "Folate",           "µg"),
    ("b12",     "Vitamin B12",      "µg"),
    ("a",       "Vitamin A (RAE)",  "µg"),
    ("d",       "Vitamin D",        "µg"),
    ("e",       "Vitamin E",        "mg"),
    ("vk",      "Vitamin K",        "µg"),
    ("c",       "Vitamin C",        "mg"),
    ("chol",    "Choline",          "mg"),
]

# Adult reference intakes (RDA/AI; range = women–men). None = no target.
TARGETS = {
    "prot": "46–56", "ala": "1.1–1.6", "fiber": "25–38", "k": "2,600–3,400",
    "ca": "1,000", "mg": "310–420", "phos": "700", "fe": "8 (men) / 18 (women)",
    "zn": "8–11", "cu": "0.9", "se": "55", "na": "< 2,300 (limit)",
    "b1": "1.1–1.2", "b2": "1.1–1.3", "b3": "14–16", "b6": "1.3",
    "fol": "400", "b12": "2.4", "a": "700–900", "d": "15", "e": "15",
    "vk": "90–120", "c": "75–90", "chol": "425–550",
}

# name, grams, per-100 g values
INGREDIENTS = [
    ("Rolled oats", 160, dict(
        kcal=379, prot=13.2, fat=6.5, sat=1.1, ala=0.1, carb=67.7, sugar=1.0, fiber=10.1,
        k=362, ca=52, mg=138, phos=410, fe=4.25, zn=3.64, cu=0.39, se=28.9, na=6,
        b1=0.46, b2=0.155, b3=1.13, b6=0.10, fol=32, b12=0, a=0, d=0, e=0.42, vk=2.0, c=0, chol=40)),
    ("Sunflower seeds", 40, dict(
        kcal=584, prot=20.8, fat=51.5, sat=4.5, ala=0.06, carb=20.0, sugar=2.6, fiber=8.6,
        k=645, ca=78, mg=325, phos=660, fe=5.25, zn=5.0, cu=1.8, se=53, na=9,
        b1=1.48, b2=0.355, b3=8.34, b6=1.35, fol=227, b12=0, a=3, d=0, e=35.2, vk=0, c=1.4, chol=55)),
    ("Whey protein", 75, dict(
        kcal=400, prot=80.0, fat=5.0, sat=3.0, ala=0, carb=10.0, sugar=7.0, fiber=0,
        k=500, ca=400, mg=60, phos=300, fe=0.5, zn=2.0, cu=0.05, se=15, na=200,
        b1=0.3, b2=1.0, b3=0.5, b6=0.3, fol=20, b12=1.5, a=0, d=0, e=0, vk=0, c=0, chol=50)),
    ("Nonfat dry milk", 60, dict(
        kcal=362, prot=36.2, fat=0.8, sat=0.5, ala=0, carb=52.0, sugar=52.0, fiber=0,
        k=1794, ca=1257, mg=110, phos=968, fe=0.32, zn=4.08, cu=0.04, se=27.3, na=535,
        b1=0.415, b2=1.55, b3=0.95, b6=0.36, fol=50, b12=4.03, a=650, d=10.5, e=0.01, vk=0.1, c=6.8, chol=169)),
    ("Ground flaxseed", 30, dict(
        kcal=534, prot=18.3, fat=42.2, sat=3.7, ala=22.8, carb=28.9, sugar=1.6, fiber=27.3,
        k=813, ca=255, mg=392, phos=642, fe=5.73, zn=4.34, cu=1.22, se=25.4, na=30,
        b1=1.64, b2=0.161, b3=3.08, b6=0.47, fol=87, b12=0, a=0, d=0, e=0.31, vk=4.3, c=0.6, chol=79)),
    ("Cocoa powder", 15, dict(
        kcal=228, prot=19.6, fat=13.7, sat=8.1, ala=0, carb=57.9, sugar=1.8, fiber=37.0,
        k=1524, ca=128, mg=499, phos=734, fe=13.86, zn=6.81, cu=3.79, se=14.3, na=21,
        b1=0.08, b2=0.24, b3=2.19, b6=0.12, fol=32, b12=0, a=0, d=0, e=0.1, vk=2.5, c=0, chol=12)),
    ("Salt", 2.5, dict(na=38758)),
    ("Dried apricots", 60, dict(
        kcal=241, prot=3.4, fat=0.5, sat=0.02, ala=0, carb=62.6, sugar=53.4, fiber=7.3,
        k=1162, ca=55, mg=32, phos=71, fe=2.66, zn=0.39, cu=0.34, se=2.2, na=10,
        b1=0.015, b2=0.074, b3=2.59, b6=0.14, fol=10, b12=0, a=180, d=0, e=4.33, vk=3.1, c=1.0, chol=14)),
    ("Raisins", 60, dict(
        kcal=299, prot=3.1, fat=0.5, sat=0.06, ala=0, carb=79.2, sugar=59.2, fiber=3.7,
        k=749, ca=50, mg=32, phos=101, fe=1.88, zn=0.22, cu=0.32, se=0.6, na=11,
        b1=0.11, b2=0.125, b3=0.77, b6=0.17, fol=5, b12=0, a=0, d=0, e=0.12, vk=3.5, c=2.3, chol=11)),
    ("Peanut butter", 100, dict(
        kcal=588, prot=25.1, fat=50.4, sat=10.3, ala=0.08, carb=19.6, sugar=5.0, fiber=6.0,
        k=558, ca=43, mg=168, phos=335, fe=1.74, zn=2.51, cu=0.47, se=4.1, na=17,
        b1=0.07, b2=0.105, b3=13.4, b6=0.44, fol=87, b12=0, a=0, d=0, e=9.1, vk=0.3, c=0, chol=63)),
    ("Honey", 60, dict(
        kcal=304, prot=0.3, fat=0, sat=0, ala=0, carb=82.4, sugar=82.1, fiber=0.2,
        k=52, ca=6, mg=2, phos=4, fe=0.42, zn=0.22, cu=0.04, se=0.8, na=4,
        b1=0, b2=0.038, b3=0.12, b6=0.02, fol=2, b12=0, a=0, d=0, e=0, vk=0, c=0.5, chol=2)),
    ("Blackstrap molasses", 40, dict(
        kcal=290, prot=0, fat=0, sat=0, ala=0, carb=75.0, sugar=55.0, fiber=0,
        k=2900, ca=820, mg=242, phos=31, fe=17.0, zn=0.29, cu=0.49, se=17.8, na=50,
        b1=0.04, b2=0.0, b3=0.93, b6=0.67, fol=0, b12=0, a=0, d=0, e=0, vk=0, c=0, chol=13)),
]
# fmt: on

ADDED_SUGAR = {"Honey", "Blackstrap molasses"}
LABELS = {k: (label, unit) for k, label, unit in NUTRIENTS}


def amounts(per100, grams):
    return {k: per100.get(k, 0) * grams / 100 for k, _, _ in NUTRIENTS}


rows = [(name, g, amounts(v, g)) for name, g, v in INGREDIENTS]
total_g = sum(g for _, g, _ in rows)
day = {k: sum(r[2][k] for r in rows) for k, _, _ in NUTRIENTS}


def fmt(x):
    if x == 0:
        return "–"
    if abs(x) >= 100:
        return f"{x:,.0f}"
    if abs(x) >= 10:
        return f"{x:.0f}"
    if abs(x) >= 1:
        return f"{x:.1f}"
    return f"{x:.2f}"


def table(keys, title):
    head = ["Ingredient", "g"] + [f"{LABELS[k][0]} ({LABELS[k][1]})" for k in keys]
    out = [f"### {title}", "", "| " + " | ".join(head) + " |",
           "|" + "|".join(["---"] + ["--:"] * (len(head) - 1)) + "|"]
    for name, g, a in rows:
        out.append("| " + " | ".join([name, fmt(g)] + [fmt(a[k]) for k in keys]) + " |")
    out.append("| " + " | ".join(["**Day total**", f"**{total_g:.0f}**"]
                                 + [f"**{fmt(day[k])}**" for k in keys]) + " |")
    out.append("| " + " | ".join(["*Per cup (÷3)*", f"*{total_g / 3:.0f}*"]
                                 + [f"*{fmt(day[k] / 3)}*" for k in keys]) + " |")
    return "\n".join(out)


def top_sources(k, n=3):
    tot = day[k]
    if tot == 0:
        return "–"
    ranked = sorted(rows, key=lambda r: r[2][k], reverse=True)[:n]
    return ", ".join(f"{name} {r[k] / tot:.0%}" for name, _, r in ranked if r[k] / tot >= 0.05)


out = []
out.append("# Daily Ration Blob: Nutrition Breakdown\n")
out.append("Generated by `python nutrition.py`. Values are estimates "
           "from generic USDA FoodData Central entries. Whey and blackstrap molasses use typical "
           "label values and vary most by brand. Nonfat dry milk is assumed to be the US kind with "
           "added vitamins A and D. Expect real batches to differ by about 10%.\n")

kcal = day["kcal"]
added = sum(a["sugar"] for name, _, a in rows if name in ADDED_SUGAR)
out.append("## Energy\n")
out.append(f"- **Batch weight:** {total_g:.0f} g, or {total_g / 3:.0f} g per cup")
out.append(f"- **Energy density:** {kcal / total_g:.1f} kcal/g")
out.append(f"- **Calories:** {kcal:,.0f} per day, {kcal / 3:,.0f} per cup")
out.append(f"- **Macro split (by calories):** {day['prot'] * 4 / kcal:.0%} protein / "
           f"{day['fat'] * 9 / kcal:.0%} fat / {day['carb'] * 4 / kcal:.0%} carbs")
out.append(f"- **Saturated fat:** {day['sat']:.0f} g ({day['sat'] * 9 / kcal:.0%} of calories; "
           "guideline is under 10%)")
out.append(f"- **Sugars:** {day['sugar']:.0f} g total. Of that, {added:.0f} g is *added* "
           f"sugar from honey and molasses ({added * 4 / kcal:.0%} of calories; guideline is "
           "under 10%). The rest is lactose from the milk and natural sugar in the dried fruit.\n")

out.append("## Where it comes from, by ingredient (whole day's batch)\n")
out.append(table(["kcal", "prot", "fat", "carb", "sugar", "fiber"], "Macros"))
out.append("")
out.append(table(["k", "ca", "mg", "fe", "zn", "na"], "Key minerals"))
out.append("")

out.append("## Daily totals against adult targets\n")
out.append("Targets are US RDA/AI values for adults, shown as a women–men range where they differ. "
           "\"Main sources\" lists the ingredients giving at least 5% of the total.\n")
out.append("| Nutrient | Per day | Per cup | Target per day | Main sources |")
out.append("|---|--:|--:|---|---|")
for k, label, unit in NUTRIENTS:
    if k in ("kcal", "fat", "sat", "carb", "sugar"):
        continue
    out.append(f"| {label} | {fmt(day[k])} {unit} | {fmt(day[k] / 3)} {unit} | "
               f"{TARGETS.get(k, '–')} | {top_sources(k)} |")

OUT_FILE = "nutrition-breakdown.md"
with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print(f"Wrote {OUT_FILE}")
