#![allow(unused)]

use std::fmt::Display;

type Tuple2<T> = (T, T);
type Tuple3<T> = (T, T, T);
type Tuple4<T> = (T, T, T, T);

pub fn map_table<T, U>(f: impl Fn(&T) -> U, table: &[impl AsRef<[T]>]) -> Vec<Vec<U>> {
    table
        .iter()
        .map(|row| row.as_ref().iter().map(&f).collect())
        .collect()
}

pub fn show_table<T: Display>(table: &[impl AsRef<[T]>]) -> String {
    table
        .iter()
        .map(|r| {
            r.as_ref()
                .iter()
                .map(|i| i.to_string())
                .collect::<Vec<String>>()
                .join("")
        })
        .collect::<Vec<String>>()
        .join("\n")
}

/// Returns a reference to an item of `table` at `pos` (as `(row, column)`).
///
/// Returns `None` if either index is out of the table's bounds, otherwise returns `Some` containing the item.
pub fn table_get<'a, T>(table: &'a [&[T]], pos: (usize, usize)) -> Option<&'a T> {
    let (r, c) = pos;
    if (r > table.len()) || (c > table[0].len()) {
        return None;
    }

    Some(&table[r][c])
}

/// Returns the top, right, bottom, and left items adjacent to the given `(row, column)` position of `table`.
///
/// Each item is an `Option` that may be `None` if the index would be out of bounds.
pub fn table_adjacent<'a, T>(
    table: &'a [impl AsRef<[T]>],
    pos: (usize, usize),
) -> Tuple4<Option<&'a T>> {
    let table_ref = table.as_ref();
    let height = table_ref.len();
    let width = table_ref[0].as_ref().len();

    let (r, c) = pos;
    let r_ok = r < height;
    let c_ok = c < width;

    if (!r_ok) && (!c_ok) {
        return (None, None, None, None);
    }

    (
        table_ref.get(r - 1).and_then(|r| r.as_ref().get(c)),
        table_ref.get(r).and_then(|r| r.as_ref().get(c + 1)),
        table_ref.get(r + 1).and_then(|r| r.as_ref().get(c)),
        table_ref.get(r).and_then(|r| r.as_ref().get(c - 1)),
    )
}

/// Returns the top, right, bottom, and left items adjacent to the given `(row, column)` position of `table`.
///
/// In contrast to `table_adjacent`, any out-of-bounds positions return the given `default`.
pub fn table_adjacent_or<'a, T>(
    table: &'a [impl AsRef<[T]>],
    pos: (usize, usize),
    default: &'a T,
) -> Tuple4<&'a T> {
    let (top, right, bottom, left) = table_adjacent(table, pos);

    (
        top.unwrap_or(default),
        right.unwrap_or(default),
        bottom.unwrap_or(default),
        left.unwrap_or(default),
    )
}
