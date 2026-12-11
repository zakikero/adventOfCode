from pathlib import Path


input_path = Path(__file__).with_name("input.txt")

def read_chars(path):
    with open(path, "r", encoding="utf-8") as f:
        while True:
            char = f.read(1)
            if char == "\n":
                continue
            if not char:
                break
            yield char
            

def map_waypoints(pattern):
    return {waypoint: index for index, waypoint in enumerate(pattern)}

def calculate_travel_distance(current_index, target_index, pattern_length):
    return pattern_length if target_index == current_index else (target_index - current_index) % pattern_length


def bot_travel(path, starting_waypoint = "r", pattern = "roygbv"):
    travel_distance = 0
    pattern_length = len(pattern)
    pattern_map = map_waypoints(pattern)
    reader = read_chars(path)
    
    waypoint_to_reach = next(reader, None)
    current_waypoint = starting_waypoint
    
    while waypoint_to_reach:
        
        current_index = pattern_map[current_waypoint]
        target_index = pattern_map[waypoint_to_reach]
        
        travel_distance += calculate_travel_distance(current_index, target_index, pattern_length)
        
        current_waypoint = waypoint_to_reach
        waypoint_to_reach = next(reader, None)
        
    return travel_distance
    
    
    
if __name__ == "__main__":
    distance = bot_travel(input_path)
    print(f"Total travel distance: {distance}")