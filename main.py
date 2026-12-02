import os

TEXT = """Miso-Butter Ramen Upgrade
Broth: 1 pack instant ramen, 1 tbsp white miso, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli crisp, 400 ml water.
Protein: 1 egg; 60 g sliced ham or firm tofu.
Vegetables: 1 spring onion, sliced; a handful of spinach.
Toppings: 1 tsp butter; 1 tsp sesame seeds.
1. Simmer 400 ml water; whisk in miso, soy, sesame oil and chilli crisp. 2. Add noodles; cook 3 min on medium, stirring once. 3. Crack in egg; poach 2 min, lid on, yolk just runny. 4. Stir in spinach 30 sec until wilted, then ham 30 sec. 5. Pour into a warm bowl; top with butter, sesame and spring onion. Eat at once.
Variations: (a) Spicy peanut: swap miso for 1 tbsp peanut butter + more chilli crisp. (b) Lemon-herb: skip chilli; finish with zest and juice of 1/2 lemon.
Tips: 1. Cook noodles 30 sec less than the pack says — they finish in the hot broth. 2. Simmer miso gently, never hard-boil it, or it turns bitter. 3. Warm the bowl with hot water first so noodles stay hot, never soggy."""

assert 1 <= len(TEXT) <= 1000, len(TEXT)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
