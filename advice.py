"""General cultural-control advice. No chemical doses on purpose."""

ADVICE = {
    "early_blight": ["Remove affected lower leaves.", "Mulch to reduce soil splash.",
                     "Rotate away from tomato and potato."],
    "late_blight": ["Contact an agriculture officer quickly; it spreads fast.",
                    "Remove and destroy infected plants.", "Avoid wetting the leaves."],
    "leaf_mold": ["Improve airflow.", "Lower humidity and water at the base."],
    "bacterial_spot": ["Use clean seed and seedlings.", "Avoid overhead watering.",
                       "Do not handle plants while wet."],
    "septoria": ["Remove spotted lower leaves.", "Mulch and water at the base.",
                 "Clear old plant debris after harvest."],
    "spider_mites": ["Check the undersides of leaves.", "Rinse mites off with water.",
                     "Avoid letting plants become dry and dusty."],
    "target_spot": ["Improve airflow between plants.", "Remove badly affected leaves.",
                    "Clear old plant debris."],
    "yellow_leaf_curl": ["Control whiteflies, which spread the virus.",
                         "Remove infected plants.", "Use resistant varieties next season."],
    "mosaic": ["Remove infected plants.", "Wash hands and tools between plants.",
               "Use clean seed or resistant varieties."],
    "healthy": ["No action needed. Keep checking the plants."],
}

DEFAULT = ["Show the leaf to a local agriculture officer to confirm."]


def advice_for(class_name):
    key = class_name.lower()
    for name, tips in ADVICE.items():
        if name in key:
            return tips
    return DEFAULT


def pretty(class_name):
    name = class_name.split("___")[-1].replace("_", " ").strip()
    return name[:1].upper() + name[1:]
