# v-final entry: the punchline hinges on texture, as the edges turn lacy and crisp in the chili-crisp oil.
import os

LINE = "One egg, basted in chili-crisp oil until the edges turn lacy and crisp, over garlicky yogurt—breakfast just filed for a promotion."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
