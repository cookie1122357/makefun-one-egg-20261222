import os

# v3: "lacy and crisp" doubles the texture cue before the promotion twist.
LINE = "One egg, basted in chili-crisp oil until the edges turn lacy and crisp, over garlicky yogurt—breakfast just filed for a promotion."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
