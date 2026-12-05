module Main where

import ArgParser (main')
import Data.List (nub, sortOn)
import Data.Ord qualified
import Util (count, readInt)

counts :: (Eq a) => [a] -> [(a, Int)]
counts xs = nub $ zip xs $ map (count xs) xs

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
