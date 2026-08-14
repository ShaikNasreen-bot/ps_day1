# ============================================================
# DIGITAL ROOT PROBLEMS
# ============================================================


# 1. 🧙‍♂️ THE MAGIC NUMBER
# A wizard has a magical number.
# Repeatedly add all the digits until only a single digit remains.
#
# Example:
# 9875 → 9+8+7+5 = 29 → 2+9 = 11 → 1+1 = 2
#
# Input: 9875
# Output: 2

n = int(input("Enter number: "))

root = 1 + (n - 1) % 9

print("Magic Digit:", root)


# ============================================================
# 2. 🚗 LUCKY CAR NUMBER
# Ravi believes a car number is lucky if its digital root is 7.
#
# Input: 2356
# Calculation:
# 2+3+5+6 = 16
# 1+6 = 7
#
# Output:
# Lucky Car
# ============================================================

n = int(input("Enter car number: "))

root = 1 + (n - 1) % 9

if root == 7:
    print("Lucky Car")
else:
    print("Not Lucky Car")


# ============================================================
# 3. 🏆 TOURNAMENT PLAYER ID
# Every player receives a unique numeric ID.
# The digital root of the ID is used as the ranking code.
#
# Input: 99999
# Output: 9
# ============================================================

n = int(input("Enter player ID: "))

root = 1 + (n - 1) % 9

print("Ranking Code:", root)


# ============================================================
# 4. 🔐 SECRET DOOR CODE
# A secret door accepts a number only if its digital root is even.
#
# Input: 45678
# Calculation:
# 4+5+6+7+8 = 30
# 3+0 = 3
#
# Since 3 is odd:
# Output:
# Door Locked
# ============================================================

n = int(input("Enter secret number: "))

root = 1 + (n - 1) % 9

if root % 2 == 0:
    print("Door Opened")
else:
    print("Door Locked")


# ============================================================
# 5. 💰 TREASURE HUNTER
# A treasure is considered special if its digital root is 9.
#
# Input: 999
# Output:
# Special Treasure
# ============================================================

n = int(input("Enter treasure amount: "))

root = 1 + (n - 1) % 9

if root == 9:
    print("Special Treasure")
else:
    print("Not Special Treasure")


# ============================================================
# 6. 🐉 DRAGON ENERGY
# A dragon has an energy value N.
# Its energy is reduced to its digital root.
# The dragon continues attacking while its energy is greater than 1.
#
# Input: 123456789
# Output: 9
# ============================================================

n = int(input("Enter dragon energy: "))

root = 1 + (n - 1) % 9

print("Final Energy:", root)


# ============================================================
# 7. 🎟️ LUCKY TICKET
# A lottery ticket is lucky if its digital root equals K.
#
# Input:
# N = 12345
# K = 6
#
# Calculation:
# 1+2+3+4+5 = 15
# 1+5 = 6
#
# Output:
# Lucky Ticket
# ============================================================

n = int(input("Enter ticket number: "))
k = int(input("Enter lucky number K: "))

root = 1 + (n - 1) % 9

if root == k:
    print("Lucky Ticket")
else:
    print("Not a Lucky Ticket")