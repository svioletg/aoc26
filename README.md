This repo is for my personal [Advent of Code](https://adventofcode.com/2026) 2026 attempts.

Python is my primary language, so most puzzles are done in it first. Most
other languages listed here are ones I'm less familiar with, but have been
trying to practice.

Where possible I've tried my best to only use standard-library or "stock"
packages in each language's solution, partially because I like the solutions to
be able to work "out of the box", and for languages I'm actively learning I
want to focus as much as I can on the fundamentals of the language itself.
*Generally* I'll make exceptions where there's little benefit in re-inventing
the wheel (completely subjective, but this is all for fun anyways), like
handling regex for example. If any solutions do use a third-party package or
dependency, a comment will be present near the top of its file explaining which
dependencies they are.

(For my Haskell solutions, I'm considering anything that ships with GHC as
standard library. "Hidden" packages that come with GHC and have to be declared
in the cabal file are not considered external packages here.)

Solutions are separated first by language folders which are set up as
packages, however applicable for that language, then each day will have its
own file/module (again, however that applies for the given language). Each
file contains the solutions for both parts, either as separate functions, or as
one function with a parameter.

Solutions can be run with the `run` bash script at the root of this repo, with
the syntax `./run <LANGUAGE> <DAY>`, e.g. `./run python day1`. Arguments are
the same for every solution CLI, that being `dayX <-i=INPUT_PATH> [-2/--part2]`,
`-i` points to the puzzle input text file, and the `-2/--part2` flag determines
whether the part 1 or part 2 solution will be run against said input. All
solution programs should produce a single stdout line containing the answer,
stderr is used for all other logging or messages. All programs should output
a line showing how long it took to run the solution function in the format
`info: took {seconds_float:.6f}s ({nanoseconds}ns)` to stderr.

## Progress

> ⭐ for part 1 completed, ⭐⭐ for part 2 completed
> 🌟 is used instead of ⭐ for the first language in which that puzzle was completed

| Day # | Python | Rust | Haskell |
| :-:   | :-:    | :-:  | :-:     |
| 1     | 🌟🌟   | ⭐⭐ | ⭐⭐    |
| 2     | 🌟🌟   |      | ⭐⭐    |
| 3     | 🌟     |      |         |
| 4     |        |      |         |
| 5     | 🌟     |      |         |
| 6     | 🌟     |      |         |
| 7     |        |      |         |
| 8     |        |      |         |
| 9     |        |      |         |
| 10    |        |      |         |
| 11    |        |      |         |
| 12    |        |      |         |
| 13    |        |      |         |
| 14    |        |      |         |
| 15    |        |      |         |
| 16    |        |      |         |
| 17    |        |      |         |
| 18    |        |      |         |
| 19    |        |      |         |
| 20    |        |      |         |
| 21    |        |      |         |
| 22    |        |      |         |
| 23    |        |      |         |
| 24    |        |      |         |
| 25    |        |      |         |
