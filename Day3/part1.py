from pathlib import Path

input_path = Path(__file__).parent / "input.txt"


# split so each character is its own element in the list
def read_input(path: Path) -> list[list[str]]:
    charmatrix = []
    with open(path, "r") as f:
        for line in f:
            charmatrix.append(list(line.strip()))

    return charmatrix


def count_squares(char_matrix: list[list[str]]):

    def count_squares_at_position(row, col):
        square_count = 0
        if char_matrix[row][col] != "#":
            return square_count

        i = row + 1
        j = col + 1
        while i < len(char_matrix) and j < len(char_matrix[i]):
            if (
                char_matrix[i][j] == "#"
                and char_matrix[row][j] == "#"
                and char_matrix[i][col] == "#"
            ):
                square_count += 1
            i += 1
            j += 1
        return square_count

    count = 0
    for row in range(len(char_matrix)):
        for col in range(len(char_matrix[row])):
            count += count_squares_at_position(row, col)
    return count


if __name__ == "__main__":
    charmatrix = read_input(input_path)
    print("Number of squares found in the matrix:" + str(count_squares(charmatrix)))
