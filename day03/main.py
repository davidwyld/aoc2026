from itertools import product
import sys
from time import sleep

HIGHLIGHT = "\033[42;30m"
RESET = "\033[0m"

def main(filename):
    with open(filename, "r") as f:
        input = f.read().strip("\n").split("\n") # strip trailing line break and split at line breaks to create a list of strings

    width = len(input[0])
    height = len(input)
    print(f"{width}x{height}")
    assert width == height, f"{width=} and {height=} are not equal"

    size = width
    count = 0

    # iterate over squares of decreasing size starting at the full height/width
    for s in range(1, size, 1):

        # iterate over the x & y position of the square (x,y) is top left position
        xy_range = range(0,size-s)
        for x,y in product(xy_range, xy_range):
            # get the characters at the four corners
            top_left = input[x][y]
            top_right = input[x][y+s]
            bottom_left = input[x+s][y]
            bottom_right = input[x+s][y+s]

            output_lines = []
            for r, row in enumerate(input):
                if x <= r <= x+s:
                    highlighted_row = (
                        row[:y]
                        + f"{HIGHLIGHT}{row[y:y+s+1]}{RESET}"
                        + row[y+s+1:]
                    )
                    output_lines.append(highlighted_row)
                else:
                    output_lines.append(row)

            print("\033[K\n".join(output_lines))

            # print(f"{s=}, {x=}, {y=}, {top_left=}, {top_right=}, {bottom_left=}, {bottom_right=}")
            print(f"{s=}, {x=}, {y=}, {top_left=}, {top_right=}, {bottom_left=}, {bottom_right=}\033[K")
            
            if top_left == top_right == bottom_left == bottom_right == "#":
                count += 1
            
            print(f"squares: {count}\033[K")

            if x == size-s-1 and y == size-s-1 and s == size-1: 
                pass
            else: # if this is not the last iteration
                print(f"\033[{size+2}F", end="", flush=True)

            if size<20:
                sleep(0.1)



if __name__ == "__main__":
    filename = sys.argv[1]
    # filename = "example_1.txt"
    # filename = "input.txt"
    main(filename)