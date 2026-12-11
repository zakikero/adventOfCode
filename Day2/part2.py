from part1 import read_chars, map_waypoints, calculate_travel_distance
from collections import defaultdict
from pathlib import Path


def count_instructions(path):
    instructions = defaultdict(int)
    reader = read_chars(path)

    for instruction in reader:
        instructions[instruction] += 1

    return instructions


def find_instructions_order(
    starting_waypoint="r", pattern="roygbv", pattern_map={}, instructions={}
):
    pattern_length = len(pattern)
    current_waypoint = starting_waypoint
    order = [starting_waypoint]

    for _ in range(pattern_length - 1):
        next_candidate = pattern[(pattern_map[current_waypoint] - 1) % pattern_length]

        if next_candidate in instructions and instructions[next_candidate] > 0:
            order.append(next_candidate)

        current_waypoint = next_candidate

    return order


def optimized_bot_travel(path, starting_waypoint="r", pattern="roygbv"):
    instruct_counts = count_instructions(path)
    pattern_map = map_waypoints(pattern)

    order = find_instructions_order(
        starting_waypoint, pattern, pattern_map, instruct_counts
    )

    FULL_TRAVEL_DISTANCE = len(pattern)
    travel_distance = 0

    for i in range(len(order) - 1):
        travel_distance += calculate_travel_distance(
            pattern_map[order[i]],
            pattern_map[order[i + 1]],
            FULL_TRAVEL_DISTANCE,
        )

        travel_distance += (instruct_counts[order[i]] - 1) * FULL_TRAVEL_DISTANCE

    return travel_distance + (instruct_counts[order[-1]]) * FULL_TRAVEL_DISTANCE


if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")

    distance = optimized_bot_travel(input_path)
    print(f"Total optimized travel distance: {distance}")
