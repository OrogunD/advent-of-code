# Day 4

[Puzzle](https://adventofcode.com/2026/day/4)

## Approach

Part 1: The printer repeats an instruction string to fill the barcode, so with an instruction length L, every position p uses instruction letter `p % L`. For each barcode I tried lengths from 1 upwards. For each length, I went through the positions, skipped the `?`s, and stored the colour each group needed in a dictionary. If a group already had a different colour stored, that length clashed. The first length with no clash is the shortest, and I added those up across all barcodes.

Part 2: The input was actually one barcode broken across lines, so I joined all the lines with `"".join()` and ran the same check on the one long barcode.

## Where I got stuck

Part 1 took a few goes. I used `//` instead of `%`, had the clash check backwards (`not in` instead of `in`), and added 1 to the total instead of the length. The biggest problem was indentation: lines that should have been inside a loop were one level out, so they ran at the wrong time and the `break` stopped the wrong loop. I also stored the colour in the wrong place, after the `break`, where it could never run.

## What I learned

- `%` again, this time to work out which instruction letter a position uses
- Using a dictionary to remember what each group must be, and checking before storing
- How `break` and `continue` work, and that `break` only stops the loop it is in
- Indentation decides which loop a line belongs to
- `"".join()` glues a list of strings into one, the opposite of `splitlines()`
- Part 2 was the same check on different data, so most of the code was reused