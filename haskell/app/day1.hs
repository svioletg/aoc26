module Main where

import qualified Data.Ord
import Data.List (nub, sortOn, sort)

import System.Console.CmdArgs (cmdArgs)

import qualified ArgParser
import Util (count, readInt)

counts :: Eq a => [a] -> [(a, Int)]
counts xs = nub $ zip xs $ map (count xs) xs

solve :: String -> Bool -> Int
solve puzzle part2 =
    product
    $ map fst
    $ take 3
    $ sort'
    $ counts
    $ map readInt (lines puzzle)
    where sort' = if part2 then sort else sortOn (Data.Ord.Down . snd)

main :: IO ()
main = do
    args <- cmdArgs (ArgParser.parser "day1") >>= ArgParser.validate
    let fp = ArgParser.inputFile args
    let doPart2 = ArgParser.part2 args

    puzzle <- readFile fp
    let answer = solve puzzle doPart2

    print answer
