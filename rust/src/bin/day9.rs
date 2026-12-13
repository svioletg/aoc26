use aoc26::{
    self, main_runner,
    util::{map_table, table_adjacent_or},
};

const CHAR_H: char = '-';
const CHAR_V: char = '|';
const CHAR_TL: char = 'F';
const CHAR_TR: char = '7';
const CHAR_BL: char = 'L';
const CHAR_BR: char = 'J';
const CHAR_DAMAGED: char = '.';
const CHAR_BLOCK: char = '#';

const FLAG_H: u8 = 1;
const FLAG_V: u8 = 2;
const FLAG_TL: u8 = 4;
const FLAG_TR: u8 = 8;
const FLAG_BL: u8 = 16;
const FLAG_BR: u8 = 32;
const FLAG_ALL: u8 = 0b111111;

const CONNECTS_ABOVE: u8 = FLAG_V | FLAG_BL | FLAG_BR;
const BLOCKS_ABOVE: u8 = CONNECTS_ABOVE ^ FLAG_ALL;

const CONNECTS_RIGHT: u8 = FLAG_H | FLAG_TL | FLAG_BL;
const BLOCKS_RIGHT: u8 = CONNECTS_RIGHT ^ FLAG_ALL;

const CONNECTS_BELOW: u8 = FLAG_V | FLAG_TL | FLAG_TR;
const BLOCKS_BELOW: u8 = CONNECTS_BELOW ^ FLAG_ALL;

const CONNECTS_LEFT: u8 = FLAG_H | FLAG_TR | FLAG_BR;
const BLOCKS_LEFT: u8 = CONNECTS_LEFT ^ FLAG_ALL;

fn flags_from_char(ch: &char) -> Option<u8> {
    match ch {
        &CHAR_DAMAGED => Some(FLAG_ALL),
        &CHAR_BLOCK => Some(0),
        &CHAR_H => Some(FLAG_H),
        &CHAR_V => Some(FLAG_V),
        &CHAR_TL => Some(FLAG_TL),
        &CHAR_TR => Some(FLAG_TR),
        &CHAR_BL => Some(FLAG_BL),
        &CHAR_BR => Some(FLAG_BR),
        _ => None,
    }
}

fn char_from_flags(flags: u8) -> char {
    match flags {
        0 => CHAR_BLOCK,
        FLAG_H => CHAR_H,
        FLAG_V => CHAR_V,
        FLAG_TL => CHAR_TL,
        FLAG_TR => CHAR_TR,
        FLAG_BL => CHAR_BL,
        FLAG_BR => CHAR_BR,
        _ => CHAR_DAMAGED,
    }
}

fn trace_time(ch: &char) -> usize {
    match ch {
        &CHAR_DAMAGED => 0,
        &CHAR_BLOCK => 0,
        &CHAR_V => 2,
        &CHAR_H => 3,
        &CHAR_TL => 5,
        &CHAR_TR => 7,
        &CHAR_BL => 11,
        &CHAR_BR => 13,
        _ => panic!("invalid trace: {}", &ch),
    }
}

fn trace_options(trace: u8, adj: (&u8, &u8, &u8, &u8)) -> u8 {
    if trace == 0 {
        return 0;
    };

    let (top, right, bottom, left) = adj;
    let mut options = trace;

    if (*top == 0) || top.is_power_of_two() {
        options ^= options
            & (if (top & CONNECTS_BELOW) > 0 {
                BLOCKS_ABOVE
            } else {
                CONNECTS_ABOVE
            });
    }
    if (*right == 0) || right.is_power_of_two() {
        options ^= options
            & (if (right & CONNECTS_LEFT) > 0 {
                BLOCKS_RIGHT
            } else {
                CONNECTS_RIGHT
            });
    }
    if (*bottom == 0) || bottom.is_power_of_two() {
        options ^= options
            & (if (bottom & CONNECTS_ABOVE) > 0 {
                BLOCKS_BELOW
            } else {
                CONNECTS_BELOW
            });
    }
    if (*left == 0) || left.is_power_of_two() {
        options ^= options
            & (if (left & CONNECTS_RIGHT) > 0 {
                BLOCKS_LEFT
            } else {
                CONNECTS_LEFT
            });
    }

    options
}

fn repair_board(board: &[impl AsRef<[char]>], board_flags: &[impl AsRef<[u8]>]) -> Vec<Vec<char>> {
    board
        .iter()
        .zip(board_flags)
        .map(|(row_chars, row_flags)| {
            row_chars
                .as_ref()
                .iter()
                .zip(row_flags.as_ref().iter())
                .map(|(ch, flags)| {
                    if ch != &CHAR_DAMAGED {
                        *ch
                    } else {
                        char_from_flags(*flags)
                    }
                })
                .collect()
        })
        .collect()
}

fn calc_trace_cost(trace: &char, pos: (usize, usize)) -> usize {
    trace_time(trace) * ((pos.0 + 1) + (pos.1 * 1000))
}

fn calc_board_cost(board: &Vec<Vec<char>>) -> usize {
    board
        .iter()
        .enumerate()
        .flat_map(|(r, row)| {
            row.iter()
                .enumerate()
                .map(move |(c, trace)| calc_trace_cost(trace, (r, c)))
        })
        .reduce(|acc, i| acc + i)
        .unwrap_or(0)
}

fn solve(puzzle: &str) -> usize {
    let board: Vec<Vec<char>> = puzzle.split('\n').map(|ln| ln.chars().collect()).collect();
    let mut board_flags: Vec<Vec<u8>> = map_table(|i| flags_from_char(i).unwrap(), &board);

    loop {
        let mut changed = false;

        board_flags = board_flags
            .iter()
            .zip(&board)
            .enumerate()
            .map(|(r, (row_flags, row_chars))| {
                row_flags
                    .iter()
                    .zip(row_chars)
                    .enumerate()
                    .map(|(c, (flags, trace))| {
                        if trace != &CHAR_DAMAGED {
                            return *flags;
                        }

                        let new_flags =
                            trace_options(*flags, table_adjacent_or(&board_flags, (r, c), &0));

                        if (!changed) && (new_flags != *flags) {
                            changed = true;
                        }

                        new_flags
                    })
                    .collect()
            })
            .collect();

        if !changed {
            break;
        }
    }

    calc_board_cost(&repair_board(&board, &board_flags))
}

fn solve2(_puzzle: &str) -> usize {
    panic!("not implemented")
}

fn main() {
    main_runner(solve, solve2);
}
