PALETTE = ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]

def level(count):
    if count == 0:
        return 0
    if count <= 2:
        return 1
    if count <= 4:
        return 2
    if count <= 6:
        return 3
    return 4
