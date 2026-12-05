-- external dependencies used:
-- - unordered-containers ^>=0.2.21.1

module Main where

import ArgParser (main')
import Data.HashMap.Strict qualified as HM
import Data.Maybe (fromJust)
import Util (enumerate')

instPattern :: String
instPattern = "roygbv"

calcDist :: String -> String -> Int
calcDist prog pat =
  foldl step 0 (zip prog $ 'r' : prog)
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
solve2 = error "not implemented"

main :: IO ()
main = main' "day2" solve solve2
