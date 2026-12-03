import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I spun it for three full minutes so the cold would be evenly distributed — you're welcome.")
