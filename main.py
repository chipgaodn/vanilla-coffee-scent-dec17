import os

ENTRY = """Midnight Lobby: Vanilla-Coffee Simmer
Mix 750ml water, 18g coarse-ground dark coffee, 1 split vanilla pod (3g, seeds scraped in), 12g dark brown sugar, 5g rolled oats, 2g dried orange peel, 1 cracked green cardamom pod (0.3g) and 0.5g fine salt in a 1-litre pan.
1. Toast the oats and coffee dry over low heat for 60 seconds, until biscuity, not smoky.
2. Add everything else; warm to 85°C, lid ajar — the salt keeps it from cloying. Never boil or leave unattended.
3. Simmer 25 minutes, topping up with 100ml hot water at minute 15. Strain if the scent turns bitter; reheat gently to refresh, discard after 2 days.
Room scent only, never on skin. It smells like a hotel lobby at midnight: silk vanilla first, espresso underneath, oat biscuit, and orange-cardamom lifting the finish.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
