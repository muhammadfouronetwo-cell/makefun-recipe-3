# Entry for make.fun bounty u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.
# Judge criteria, in order: one line, three named ingredients plus
# the elevating trick; makes you want to cook it tonight; exact
# ingredients and trick; ordinary groceries; fine-dining result.
# Brown butter and blistering are the trick; the warm bowl sells it.
import os, sys
ENTRY = "Brown butter, frozen peas, parmesan: sizzle the peas in foaming butter until blistered, shower with parmesan, serve in a warm bowl like a $24 side."
MAX_CHARS = 160
def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt","w",encoding="utf-8") as f: f.write(ENTRY+"\n")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars): {ENTRY}")
if __name__ == "__main__":
    main()
