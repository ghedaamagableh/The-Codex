from alchemy.grimoire.validator import validate_ingredients
from alchemy.grimoire.spellbook import record_spell

print("=== Circular Curse Breaking ===\n")

print("Testing ingredient validation:")
try:
    print(f'validate_ingredients("fire air"): '
          f'{validate_ingredients("fire air")}')
except Exception as e:
    print(f"Error: {e}")
try:
    print(f'validate_ingredients("dragon scales"): '
          f'{validate_ingredients("dragon scales")}')
except Exception as e:
    print(f"Error: {e}")

print("\nTesting spell recording with validation:")
try:
    print(f'record_spell("Fireball", "fire air"): '
          f'{record_spell("Fireball", "fire air")}')
except Exception as e:
    print(f"Error: {e}")
try:
    print(f'record_spell("Dark Magic", "shadow"): '
          f'{record_spell("Dark Magic", "shadow")}')
except Exception as e:
    print(f"Error: {e}")

print("\nTesting late import technique:")
try:
    print(f'record_spell("Lightning", "air"): '
          f'{record_spell("Lightning", "air")}')
except Exception as e:
    print(f"Error: {e}")

print("\nCircular dependency curse avoided using late imports!")
print("All spells processed safely!")