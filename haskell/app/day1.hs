{-
    external dependencies used:
    - hashable ^>=1.5.1.0*
    - unordered-containers ^>=0.2.21.1

    *(only from import, used in Util.counts)
-}

module Main where

import ArgParser (main')
import Data.HashMap.Strict qualified as HM
import Data.List (sortOn)
import Data.Ord qualified
import Util (counts, readInt)

solve :: Bool -> String -> Int
solve part2 puzzle =
  product
    $ map fst
    $ take 3
    $ sort'
    $ HM.toList
    $ counts
    $ map readInt (lines puzzle)
  where
    sort' = if part2 then sortOn snd else sortOn (Data.Ord.Down . snd)

main :: IO ()
main = main' "day1" (solve False) (solve True)
