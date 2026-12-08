use std::collections::HashMap;

use aoc26::{self, main_runner};

fn solve(puzzle: &str, part2: bool) -> i64 {
    let ns = puzzle.split('\n').map(|i| i.parse::<u32>().unwrap());
    let mut counted: HashMap<u32, usize> = HashMap::new();

    for n in ns {
        counted.entry(n).and_modify(|i| *i += 1).or_insert(1);
    }

    let mut sorted_ns: Vec<_> = counted.iter().collect();
    if part2 {
        sorted_ns.sort_by(|a, b| a.1.cmp(b.1));
    } else {
        sorted_ns.sort_by(|a, b| b.1.cmp(a.1));
    }

    sorted_ns.iter().take(3).map(|i| i64::try_from(*i.0).unwrap()).product()
}

fn main() {
    main_runner(|p| solve(p, false), |p| solve(p, true));
}
