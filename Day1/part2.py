from part1 import Top3IDs
from pathlib import Path
from math import prod


input_path = Path(__file__).with_name("input.txt")

if __name__ == "__main__":
    top3 = Top3IDs(input_path, isMostFreq=False)
    print(f"Bottom 3 IDs: {top3}")
    
    result = prod(top3)
    print(f"Product of Bottom 3 IDs: {result}")
    
    