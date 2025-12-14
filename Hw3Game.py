import random



class Character:
    def __init__(self, name, max_hp, attack, healing, modifier, friendly):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.attack = attack
        self.healing = healing
        self.modifier = modifier
        self.friendly = friendly
    def alive(self):
        return self.hp > 0
    def damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
    def healU(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp




def diff():
    while True:
        d = input("diffculty (1,2,3) ")
        if d in ("1", "2", "3"):
            d = int(d)
            break
    return 1.1 - d/10, 0.9 + d/10

def mTeam(mod):
    team = []
    for i in range(3):
        name = input(f"Soldier {i+1} name: ") or f"Soldier_{i+1}"
        team.append(Character(name, 100, 20, 15, mod, True))
    return team

def mEnemy(names, mod):
    return [Character(n, 100, 20, 15, mod, False) for n in names]

def liv(chars):
    return [c for c in chars if c.alive()]



def stat(f, e):
    print("\nUr squad:")
    for i, c in enumerate(f, 1):
        print(i, c.name, c.hp, "HP" if c.alive() else "KO")
    print("\nEnemies:")
    for i, c in enumerate(e, 1):
        print(i, c.name, c.hp, "HP" if c.alive() else "KO")
    print()

def player_turn(f, e):
    if not liv(f) or not liv(e):
        return
    print("Ur turn")
    while True:
        c = int(input("Choose soldier (1–3): ")) - 1
        if 0 <= c < 3 and f[c].alive():
            actor = f[c]
            break
    a = input("Attack (a) or Heal (h): ").lower()
    if a == "h":
        amt = int(actor.healing * actor.modifier)
        actor.healU(amt)
        print(actor.name, "heals", amt, "HP")
    else:
        while True:
            t = int(input("Choose enemy (1–3): ")) - 1
            if 0 <= t < 3 and e[t].alive():
                target = e[t]
                break
        dmg = int(actor.attack * actor.modifier)
        target.damage(dmg)
        print(actor.name, "hits", target.name, "for", dmg)
        if not target.alive():
            print(target.name, "KO")

def enemy_turn(f, e):
    if not liv(f) or not liv(e):
        return
    print("enemy")
    actor = random.choice(liv(e))
    action = random.choice(["a", "h"])
    if action == "h":
        amt = int(actor.healing * actor.modifier)
        actor.healU(amt)
        print(actor.name, "heal", amt)
    else:
        target = random.choice(liv(f))
        dmg = int(actor.attack * actor.modifier)
        target.damage(dmg)
        print(actor.name, "hits", target.name, dmg)
        if not target.alive():
            print(target.name, "KO")

def battle(f, e, name):
    print("\n", name,)
    while liv(f) and liv(e):
        stat(f, e)
        player_turn(f, e)
        if not liv(e):
            break
        enemy_turn(f, e)
    return bool(liv(f))

def main():
    intro = (
        "The year is 1990. You and a few old friends from your hometown of Reading, "
        "Pennsylvania decided to join the Army and put some meaning into your life. "
        "What seemed (somewhat) harmless quickly turned as Operation Desert Storm had "
        "you and your buddies shipped out to Saudi Arabia overnight.\n\n"
        "After weeks on end in a sandy wasteland, you finally get news from back home; "
        "and it’s bad. Tensions between the two countries have grown enough to not just "
        "make nuclear warfare a possibility, but a necessity.\n\n"
        "The locals in the small town of al-Khafji heard the unfortunate news, and told "
        "you and your friends about a secret: Beneath a cave just south of the city, "
        "there lies one of the missing scrolls from the library of Alexandria. The scroll "
        "was taken by leaders across time, and it is said to have a spell that, if used,\n"
        "can manipulate and change the mind of any human, exactly what is needed to stop "
        "the nuclear attacks.\n\n"
        "Late into the night, you leave the base and you and your two friends find the cave..."
    )
    print()
    print()
    print(intro)
    print()
    print()
    input("\nPress ENTER to step into the cave")
    print()
    print("RIZK: Finding the Lost Scroll\n")
    fmod, emod = diff()
    f = mTeam(fmod)

    w1 = mEnemy(["Sand rat", "Ancient Worm", "Large snake"], emod)
    if not battle(f, w1, "Cave Entrance"):
        return print("You were defeated in the cave entrance. The world burns.")

    w2 = mEnemy(["Khafji Raider", "Desert Sniper", "Mine Layer"], emod + 0.1)
    if not battle(f, w2, "Deep Tunnels"):
        return print("You fell deep beneath al-Khafji. The scroll is lost.")

    print("\nYou reach a hidden chamber beneath the cave. A stone altar holds an ancient scroll.")
    print("As you lift it, a shadow moves… the final guardian appears!")

    boss = [Character("Ancient Guardian", 200, 25, 20, emod + 0.3, False)]
    if not battle(f, boss, "Final Guardian of the Scroll"):
        return print("The guardian defeats you. Nuclear war cannot be stopped.")

    print("\nWith the guardian defeated, you seize the scroll of Alexandria.")
    print("You and your friends race back to command, ready to change the minds that would start the war.")

main()