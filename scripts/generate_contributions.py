PALETTE = [
    "#ebedf0",  # 0 - No contributions
    "#c6eacb",  # 1–2 - Very light
    "#9be9a8",  # 3–4 - Light
    "#6fce83",  # 5–7 - Medium light
    "#40b85c",  # 8–10 - Medium
    "#269447",  # 11–15 - Dark
    "#167532",  # 16–20 - Very dark
    "#0e5425"   # 21+ - Deepest green
]

def level(count):
    if count == 0:
        return 0
    if count <= 2:
        return 1
    if count <= 4:
        return 2
    if count <= 7:
        return 3
    if count <= 10:
        return 4
    if count <= 15:
        return 5
    if count <= 20:
        return 6
    return 7
