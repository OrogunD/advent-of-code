# Day 2

[Puzzle](https://adventofcode.com/2026/day/2)

## Approach

Part 1: Gave each colour a position in the `roygbv` cycle (r=0 up to v=5), then went through the program letter by letter. For each move, the distance is the target position minus the current position, wrapped with `% 6` so going past violet back round to red still gives the right forward distance. If the result is 0, the robot is already on that colour and has to go a full lap, so the distance is 6. Added each distance to a running total and moved the robot to the new position.

Part 2: Counted how many of each colour the program has, then at every step picked whichever remaining colour would move the robot the furthest from where it is. Added that distance, took one off that colour's count, moved the robot there, and repeated until every letter was used.

## Where I got stuck

Part 1: I first misread the puzzle as needing the distance from red back to red, when it just means adding up every move in the program. My first answer was too low because my dictionary used full colour names ("red") instead of the letters in the input ("r"), so nothing matched and it returned 0. After fixing that it was still too low, because I had not handled moving to the same colour (distance 6) and had not saved the file before running it.

Part 2: I had the right pieces but arranged them wrong. My "find the best" check ran once outside the loop and compared how many of each colour I had instead of how far each one would move the robot. It needed to sit inside a loop that runs once per move.

## What I learned

- The `%` (remainder) operator for things that wrap round in a loop, like a clock
- The difference between `=` (set a value) and `==` (check if equal)
- The "best so far" pattern for finding the biggest option in a list
- Reusing the Day 1 tally idea, and writing it as `program.count(color)` instead of counting by hand
- Testing against the puzzle's small examples before submitting, since a wrong answer means waiting before trying again