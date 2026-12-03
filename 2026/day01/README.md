# Day 1

[Puzzle](https://adventofcode.com/2026/day/1)

## Approach

Part 1: Counted how many times each ID appears using a dictionary, sorted the IDs by their count (most common first), then multiplied the top three IDs together.

Part 2: Same counts, sorted the other way round (least common first), and multiplied the bottom three.

## Where I got stuck

Getting a dictionary sorted by its values rather than its keys. `sorted(counts, key=counts.get, reverse=True)` was new to me. I also hit a `FileNotFoundError` because I ran the script from the repo root instead of the day's folder.

## What I learned

- Building a tally with a dictionary, adding IDs as they appear
- `sorted()` with `key=` to choose what to sort by
- Converting text to numbers with `int()` before doing maths