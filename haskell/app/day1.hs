module Main where

import ArgParser (main')
import Data.List (sortOn)
import Data.Ord qualified
import Util (counts, readInt)

solve :: Bool -> String -> Int
solve part2 puzzle =
  product
    $ map fst
    $ take 3
    $ sort'
    $ counts
    $ map readInt (lines puzzle)
  where
    sort' = if part2 then sortOn snd else sortOn (Data.Ord.Down . snd)

main :: IO ()
main = main' "day1" (solve False) (solve True)
