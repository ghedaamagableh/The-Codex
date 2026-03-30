import alchemy.elements
from alchemy.elements import create_water
from alchemy.potions import healing_potion as heal
from alchemy.elements import create_fire, create_earth
from alchemy.potions import strength_potion

print("=== Import Transmutation Mastery ===\n")

print("Method 1 - Full module import:")
try:
    print(f"alchemy.elements.create_fire(): "
          f"{alchemy.elements.create_fire()}\n"
          )
except Exception as e:
    print(f"Error: {e}")

print("Method 2 - Specific function import:")
try:
    print(f"create_water(): {create_water()}\n")
except Exception as e:
    print(f"Error: {e}")

print("Method 3 - Aliased import:")
try:
    print(f"heal(): {heal()}\n")
except Exception as e:
    print(f"Error: {e}")

print("Method 4 - Multiple imports:")
try:
    print(f"create_earth(): {create_earth()}")
except Exception as e:
    print(f"Error: {e}")
try:
    print(f"create_fire(): {create_fire()}")
except Exception as e:
    print(f"Error: {e}")
try:
    print(f"strength_potion(): {strength_potion()}")
except Exception as e:
    print(f"Error: {e}")

print("\nAll import transmutation methods mastered!")