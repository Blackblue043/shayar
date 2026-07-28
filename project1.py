import random as r

print("=" * 60)
print("              🎲 THE GAME OF CHANCE 🎲")
print("=" * 60)

print("""
RULES
------------------------------------------------------------
1. There will be 4 players.
2. Each player gets 6 chances.
3. If the generated score is 8, the player is OUT.
4. Normal Scores : 0, 1, 2, 3, 4, 6
5. Bonus Scores :
      5 = 4 Normal + 1 Bonus
      7 = 6 Normal + 1 Bonus
6. Highest total score wins.
------------------------------------------------------------
""")

a = []
b = {}

# Player Names
for i in range(1, 5):
    n = input(f"Enter the name of Player {i}: ").upper()
    a.append(n)

print("\n" + "=" * 60)
print("                LET THE GAME BEGIN!")
print("=" * 60)

# Game
for i in a:

    x = input(f"\n{i}, Enter 1 to play: ")

    if x != "1":
        print("Invalid Input! Turn Skipped.")
        b[i] = 0
        continue

    t = 0

    print("-" * 50)

    for j in range(1, 7):

        input(f"Chance {j} - Press ENTER to continue...")

        s = r.randint(0, 8)

        print(f"\nGenerated Score : {s}")

        if s == 8:
            print("❌ You are OUT!")
            break

        elif s == 0:
            print("No points this time.")

        elif s == 5:
            print("🎉 Bonus! 4 Normal + 1 Bonus")

        elif s == 6:
            print("Excellent! You scored 6 points.")

        elif s == 7:
            print("🌟 Super Bonus! 6 Normal + 1 Bonus")

        else:
            print(f"You scored {s} points.")

        t += s

        print(f"Current Total : {t}")
        print("-" * 40)

    b[i] = t

# Scoreboard
print("\n")
print("=" * 60)
print("                 FINAL SCOREBOARD")
print("=" * 60)

c = sorted(b.items(), key=lambda x: x[1], reverse=True)

p = 1

for i, j in c:
    print(f"{p}. {i:<20} {j} Points")
    p += 1

print("=" * 60)
print(f"🏆 WINNER : {c[0][0]} ({c[0][1]} Points)")
print("=" * 60)

print("\n🎉 THANK YOU FOR PLAYING! 🎉")