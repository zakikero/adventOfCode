from pathlib import Path
from collections import defaultdict
from math import prod

input_path = Path(__file__).with_name("input.txt")

def Top3IDs(input_path, isMostFreq=True) -> List[int]:
    
    Ids = defaultdict(int)
    
    with open(input_path, "r") as f:
       for num in f:
           Ids[int(num.strip())] += 1
           
           
    return [id for id, _ in sorted(Ids.items(), key=lambda x: x[1], reverse=isMostFreq)][:3]
    


if __name__ == "__main__":
    top3 = Top3IDs(input_path)
    print(f"Top 3 IDs: {top3}")
    
    result = prod(top3)
    print(f"Product of Top 3 IDs: {result}")