# Day 3

[Puzzle](https://adventofcode.com/2026/day/3)

## Approach

Part 1: Treated every tree as a possible top-left corner and tried every square size that fits on the grid. A square counts if the top-right, bottom-left and bottom-right corners are also trees. Only the corners matter, so there was no need to check the edges.

Part 2: Squares can now be rotated, so I stored every tree position in a set and looked at every pair of trees as one side of a square. Turning that side 90° (swap the row and column change and flip one sign) gives the step to the other two corners. If both are trees it is a square. Each square is found 4 times, once from each side, so I divided the count by 4.

## Where I got stuck

Part 1: I first tried walking round the edges of the square, then wrote separate if statements for each corner, which counted pairs of trees instead of squares and crashed with an IndexError near the edge of the grid. The fix was one if statement joining all four corner checks with `and`.

Part 2: The idea of rotating a side by 90° was new. I also had bugs from mixing up `dr` and `dc` and using old variable names, which the puzzle's example grids caught before I submitted again.

## What I learned

- Grid coordinates with `grid[row][col]`
- Python stops checking an `and` condition at the first false part, which can be used to avoid going off the grid
- Sets for fast "is this in here?" checks, and tuples to store a (row, col) position
- Rotating a step by 90° by swapping the numbers and flipping one sign
- Testing against every example, not just one, because an all-`#` grid can hide bugs