-- external dependencies used:
-- - unordered-containers ^>=0.2.21.1

module Main where

import ArgParser (main')
import Data.HashMap.Strict qualified as HM
import Data.List (elemIndex, sortOn)
import Data.Maybe (fromJust)
import Data.Ord qualified
import Util (enumerate')

instPattern :: String
instPattern = "roygbv"

calcDist :: String -> String -> Int
calcDist prog pat =
  foldl' step 0 (zip prog $ 'r' : prog)
  where
    step acc (i, pos) = acc + (iVal - pVal + (if iVal <= pVal then patLen else 0))
      where
        iVal = fromJust $ HM.lookup i idxmap
        pVal = fromJust $ HM.lookup pos idxmap
    idxmap = HM.fromList (enumerate' pat)
    patLen = length pat

solve :: String -> Int
solve puzzle = calcDist puzzle "roygbv"

solve2 :: String -> Int
solve2 puzzle =
  calcDist (optimized puzzle) pat
  where
    pat = "roygbv"
    optimized = sortOn (ord' . fromJust . flip elemIndex pat)
      where
        ord' 0 = Left ()
        ord' x = Right (Data.Ord.Down x)

main :: IO ()
main = main' "day2" solve solve2
