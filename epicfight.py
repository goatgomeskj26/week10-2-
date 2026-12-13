import random
from pathlib import Path


def read_file(filename):
    path = Path(__file__).with_name(filename)

    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    items = []

    for line in lines:
        if line.strip():
            items.append(line.strip())

    return items


def calculate_attack(weapon):
    return 10 + random.randint(0, len(weapon))


heroes = read_file("heroes.txt")
villains = read_file("villains.txt")
weapons = read_file("weapons.txt")

hero = random.choice(heroes)
villain = random.choice(villains)

hero_weapon = random.choice(weapons)
weapons.remove(hero_weapon)
villain_weapon = random.choice(weapons)

hero_health = 100
villain_health = 100
round_number = 1

print("EPIC FIGHT!")
print(hero, "vs", villain)
print(hero, "has", hero_weapon)
print(villain, "has", villain_weapon)

while hero_health > 0 and villain_health > 0:

    print("\nRound", round_number)

    hero_damage = calculate_attack(hero_weapon)
    villain_health -= hero_damage

    if villain_health < 0:
        villain_health = 0

    print(hero, "attacks with", hero_weapon)
    print("Damage:", hero_damage)
    print(villain, "health:", villain_health)

    if villain_health == 0:
        break

    villain_damage = calculate_attack(villain_weapon)
    hero_health -= villain_damage

    if hero_health < 0:
        hero_health = 0

    print(villain, "attacks with", villain_weapon)
    print("Damage:", villain_damage)
    print(hero, "health:", hero_health)

    round_number += 1

print("\nGAME OVER!")

if hero_health > 0:
    print(hero, "wins!")
else:
    print(villain, "wins!")