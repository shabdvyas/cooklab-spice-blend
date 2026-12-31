"""CookLab Spice Blend Builder - design, scale and rate spice blends."""
from dataclasses import dataclass

@dataclass
class Spice:
    name: str
    parts: float          # relative proportion in the blend
    scoville: int = 0     # approximate SHU of the pure spice
    note: str = "earthy"  # warm / earthy / sweet / hot / citrus

BLENDS = {
    "Garam Masala": [Spice("cumin", 4, 0, "earthy"), Spice("coriander", 4, 0, "citrus"),
                     Spice("cardamom", 2, 0, "sweet"), Spice("cinnamon", 2, 0, "warm"),
                     Spice("black pepper", 1, 3000, "hot"), Spice("cloves", 1, 0, "warm")],
    "Taco Seasoning": [Spice("chilli powder", 4, 2500, "hot"), Spice("cumin", 3, 0, "earthy"),
                       Spice("paprika", 2, 500, "sweet"), Spice("garlic powder", 2, 0, "earthy"),
                       Spice("oregano", 1, 0, "earthy"), Spice("cayenne", 0.5, 40000, "hot")],
    "Chai Masala": [Spice("ginger", 3, 0, "warm"), Spice("cardamom", 2, 0, "sweet"),
                    Spice("cinnamon", 2, 0, "warm"), Spice("cloves", 1, 0, "warm"),
                    Spice("black pepper", 1, 3000, "hot"), Spice("fennel", 1, 0, "sweet")],
}

def scale_blend(spices, target_grams):
    total_parts = sum(s.parts for s in spices)
    return [(s, target_grams * s.parts / total_parts) for s in spices]

def heat_rating(spices):
    total = sum(s.parts for s in spices)
    shu = sum(s.parts * s.scoville for s in spices) / total
    if shu < 100: label = "mild"
    elif shu < 1000: label = "gentle warmth"
    elif shu < 5000: label = "medium heat"
    else: label = "hot"
    return shu, label

def balance(spices):
    total = sum(s.parts for s in spices)
    notes = {}
    for s in spices:
        notes[s.note] = notes.get(s.note, 0) + s.parts / total * 100
    return dict(sorted(notes.items(), key=lambda kv: -kv[1]))

def show_blend(name, spices, grams):
    shu, label = heat_rating(spices)
    print(f"\n{name} - {grams} g batch  (heat: ~{shu:,.0f} SHU, {label})")
    print("-" * 52)
    for spice, weight in scale_blend(spices, grams):
        bar = "#" * max(1, round(weight))
        print(f"  {spice.name:<16} {weight:6.1f} g  {bar}")
    bal = ", ".join(f"{k} {v:.0f}%" for k, v in balance(spices).items())
    print(f"  Flavour balance: {bal}")
    tbsp = grams / 7  # roughly 7 g per tablespoon of ground spice
    print(f"  Yield: about {tbsp:.1f} tbsp - use 1-2 tsp per serving")

def main():
    for name, spices in BLENDS.items():
        show_blend(name, spices, 100)
    print("\nCustom half-batch of Taco Seasoning:")
    show_blend("Taco Seasoning (half)", BLENDS["Taco Seasoning"], 50)

if __name__ == "__main__":
    main()
