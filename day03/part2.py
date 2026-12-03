from itertools import combinations, product
import sys
import math

def other_two_corners(a,b):

    c = ((a[0]+b[0]-(b[1]-a[1]))/2, (a[1]+b[1]+(b[0]-a[0]))/2)
    d = ((a[0]+b[0]+(b[1]-a[1]))/2, (a[1]+b[1]-(b[0]-a[0]))/2)

    return c, d

def main(filename):
    with open(filename, "r") as f:
        input = f.read().strip("\n").split("\n") # strip trailing line break and split at line breaks to create a list of strings

    width = len(input[0])
    height = len(input)
    print(f"{width}x{height}")
    assert width == height, f"{width=} and {height=} are not equal"

    
    count = 0

    # identify all the trees/hashes
    trees = []
    for x,y in product(range(0,width), range(0,height)):
        # print(f"{x=}, {y=}")
        if input[x][y] == "#":
            trees.append((x,y))

    # print("\n".join(input))
    # print(trees)
    print(f"total trees: {len(trees)}")

    # iterate all the quadruplets of trees/hashes
    square_count = 0
    tree_combinations = combinations(trees, 2)
    num_combinations = math.comb(len(trees), 2)
    print(f"total pairs: {num_combinations}")

    tree_set = set(trees)

    for a,b in tree_combinations:
        c,d = other_two_corners(a,b)

        if c in tree_set and d in tree_set:
            square_count += 1

    square_count = square_count/2

    print(f"{square_count=}")



if __name__ == "__main__":
    filename = sys.argv[1]
    main(filename)