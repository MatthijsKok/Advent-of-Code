#![warn(clippy::pedantic)]
#![warn(clippy::nursery)]

use tracing::info;
use tracing_subscriber::fmt::format::FmtSpan;

mod day01;
// mod day02;
// mod day03;
// mod day04;
// mod day05;
// mod day06;
// mod day07;
// mod day08;
// mod day09;
// mod day10;
// mod day11;
// mod day12;
// mod day13;
// mod day14;
// mod day15;
// mod day16;
// mod day17;
// mod day18;
// mod day19;
// mod day20;
// mod day21;
// mod day22;
// mod day23;
// mod day24;
// mod day25;

fn main() {
    let tracing_subscriber = tracing_subscriber::FmtSubscriber::builder()
        .with_max_level(tracing::Level::TRACE)
        .with_span_events(FmtSpan::CLOSE)
        .finish();
    tracing::subscriber::set_global_default(tracing_subscriber).unwrap();
    info!("Hello, Advent of Code!");

    // let span = tracing::info_span!("total_runtime");
    // let _enter = span.enter();

    let day01_input = include_str!("day01/input.txt");
    assert_eq!(day01::solve_part1(day01_input), 0);
    assert_eq!(day01::solve_part2(day01_input), 0);

    // let day02_input = include_str!("day02/input.txt");
    // assert_eq!(day02::solve_part1(day02_input), 0);
    // assert_eq!(day02::solve_part2(day02_input), 0);

    info!("See you next year!");
}
