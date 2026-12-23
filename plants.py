PLANTS = [
    ("Basil", 2, 3),
    ("Fern", 4, 5),
    ("Cactus", 14, 6),
    ("Peace lily", 7, 9),
]


def main():
    for name, every, waited in PLANTS:
        status = "water today" if waited >= every else "fine"
        print(f"{name:12} {status}")


main()
