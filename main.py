import os

ENTRY = "★☆☆☆☆ Emptied at 2 a.m. for limited-edition sneakers and a meditation app he never opens, then blamed at rent time for being empty."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
