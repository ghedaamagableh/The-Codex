import alchemy.transmutation.basic
from alchemy.transmutation.advanced import philosophers_stone, elixir_of_life
import alchemy.transmutation

print("\n=== Pathway Debate Mastery ===\n")

print("Testing Absolute Imports (from basic.py):")
try:
    print(f"lead_to_gold(): {alchemy.transmutation.basic.lead_to_gold()}")
except Exception as e:
    print(f"Error: {e}")
try:
    print(f"stone_to_gem(): {alchemy.transmutation.basic.stone_to_gem()}\n")
except Exception as e:
    print(f"Error: {e}")

print("Testing Relative Imports (from advanced.py):")
try:
    print(f"philosophers_stone(): {philosophers_stone()}")
except Exception as e:
    print(f"Error: {e}")
try:
    print(f"elixir_of_life(): {elixir_of_life()}\n")
except Exception as e:
    print(f"Error: {e}")

print("Testing Package Access:")
try:
    print(f"alchemy.transmutation.lead_to_gold(): "
          f"{alchemy.transmutation.lead_to_gold()}")
except Exception as e:
    print(f"Error: {e}")
try:
    print(
        f"alchemy.transmutation.philosophers_stone(): "
        f"{alchemy.transmutation.philosophers_stone()}"
        )
except Exception as e:
    print(f"Error: {e}")

print("\nBoth pathways work! Absolute: clear, Relative: concise")