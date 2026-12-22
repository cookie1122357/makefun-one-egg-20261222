import os

# v1 draft breakfast line.
LINE = "One egg, fried in duck fat with lacy edges, crowned with chili crunch and flaky salt, rescued my toast from a very bleak breakfast."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
