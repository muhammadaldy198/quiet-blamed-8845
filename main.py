"""Umbrella excuse, triple accusation rebuild.

Gate: one line, umbrella voice, cap 280.
Indoors prep margin only 49 vs parachute 47.
New mechanism stacks three owner offences:
indoors twice, taxi abandonment, blaming rain.
87 chars, bench 53 vs indoors 49.
Each offence makes vanishing more justified.
The rain is the only loyal party here.
"""
import os

LINE = (
    "You opened me indoors twice, left me in a taxi, "
    "then blamed the rain; I chose the rain."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
