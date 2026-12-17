import os

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4 g ceremonial matcha, 60 g water at 75°C, 10 g honey or syrup, 180 g cold milk, 120 g ice.
1. Sift matcha into a bowl, add water, whisk fast in an M motion 20-30 seconds until smooth and foamy, no clumps.
2. Put ice in a glass, add milk and sweetener, stir once.
3. Pour matcha slowly over ice for clean layers; stir to drink.
Tip: 75°C, never boiling, keeps matcha sweet not bitter; 1:15 matcha-to-water stays strong under milk."""

def main():
    assert 1 <= len(ENTRY) <= 500, "entry must fit the 1-500 character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
