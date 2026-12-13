pub mod util;

use std::{self, fmt::Display};

use clap::Parser;

#[derive(Parser, Debug)]
#[command(author, version, about, long_about = None)]
struct Args {
    #[arg(short = 'i')]
    input_file: String,
    #[arg(short = '2', default_value_t = false)]
    do_part2: bool,
}

pub fn main_runner<T: Display>(p1_solve: fn(&str) -> T, p2_solve: fn(&str) -> T) -> () {
    let args = Args::parse();

    let content: String = std::fs::read_to_string(&args.input_file).unwrap();
    let puzzle: &str = content.trim();

    let solver = if args.do_part2 { &p2_solve } else { &p1_solve };

    let t_start = std::time::Instant::now();
    let result = solver(&puzzle);
    let duration = t_start.elapsed();

    println!("{}", result);
    eprintln!(
        "info: took {:.6}s ({}ns)",
        &duration.as_secs_f64(),
        &duration.as_nanos()
    );
}
