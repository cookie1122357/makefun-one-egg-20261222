import os

# v2: one technique (chili-crisp baste) plus garlicky yogurt, promotion twist.
LINE = "One egg, basted in chili-crisp oil until the edges lace, over garlicky yogurt—breakfast just filed for a promotion."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
