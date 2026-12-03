# from time import sleep

# TOTAL = 10

# for i in range(TOTAL):
#     sleep(0.5)

#     print("first line:", i)

#     # if last index -> print without move cursor
#     if(i == TOTAL - 1):
#         print("second line:", i + 1)
#     else:
#         print("second line:", i + 1, end="\033[F")
        

# from time import sleep

# TOTAL = 10
# for i in range(TOTAL):
#     sleep(0.5)
#     print("first line:", i)
#     print("second line:", i + 1)
#     if i < TOTAL -1:
#         print("\033[2F", end="")


# from time import sleep


# TOTAL = 10

# for i in range(TOTAL):
#     sleep(0.5)

#     print("first line:", i)

#     print("second line:", i + 1)

#     # if last index -> print without move cursor
#     if(i == TOTAL - 1):
#         print("third line:", i + 2)
#     else:
#         print("third line:", i + 2, end="\033[2F")


import time

for i in range(101):
    # \033[K clears any leftover characters from a longer previous line
    print(f"\rProgress: {i}%\033[K", end="", flush=True)
    time.sleep(0.05)

print()


# import time

# for i in range(1, 6):
#     print(f"Task 1: {i * 20}%\033[K")
#     print(f"Task 2: {i * 10}%\033[K")
    
#     if i < 5:
#         print("\033[2F", end="", flush=True)  # Move cursor up 2 lines
#         time.sleep(0.5)


# grid = [
#     "#...#",
#     ".....",
#     ".....",
#     ".....",
#     "#...#",
# ]

# # Define the square region to highlight (inclusive)
# r1, c1 = 1, 1  # Top-left corner (row 1, col 1)
# r2, c2 = 3, 3  # Bottom-right corner (row 3, col 3)

# HIGHLIGHT = "\033[43;30m"  # Yellow background, black text (or use "\033[7m" to invert colors)
# RESET = "\033[0m"

# output_lines = []
# for r, row in enumerate(grid):
#     if r1 <= r <= r2:
#         # Slice the row into: before highlight | highlighted section | after highlight
#         highlighted_row = (
#             row[:c1]
#             + f"{HIGHLIGHT}{row[c1:c2 + 1]}{RESET}"
#             + row[c2 + 1:]
#         )
#         output_lines.append(highlighted_row)
#     else:
#         output_lines.append(row)

# print("\n".join(output_lines))