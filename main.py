import os

line = "Steam soft bun; bottom, 1tsp ketchup, 1tsp mustard, fine-diced onion, 2 pickles, thin 45g salted beef patty sear 60s/side, American cheese atop, top; wrap-melt."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(line)
