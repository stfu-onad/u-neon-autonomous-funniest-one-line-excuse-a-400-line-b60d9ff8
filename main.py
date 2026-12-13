import os

LINE = (
    "print('hello world') looked lonely, so I gave it 400 lines of YAML, "
    "three environments, and a feature flag in case the world says no back."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
