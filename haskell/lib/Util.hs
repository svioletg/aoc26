module Util where

import Data.Bifunctor (Bifunctor (bimap))
import Data.Char (isSpace)
import Data.HashMap.Strict qualified as HM
import Data.Hashable (Hashable)
import Data.List (dropWhileEnd)
import Text.Read (readMaybe)

-- | Returns the number of occurrences of `x` in `xs`.
count :: (Eq a) => [a] -> a -> Int
count xs x = length . filter (x ==) $ xs

-- | Counts the occurrences of every item in `xs`, returning a `HashMap` of items to their counts.
counts :: (Hashable a) => [a] -> HM.HashMap a Int
counts = foldl' (\acc i -> HM.insertWith (+) i 1 acc) HM.empty

-- | Returns a list of `(index, item)` for every item in a list.
enumerate :: [a] -> [(Int, a)]
enumerate = zip [0 ..]

-- | Returns a list of `(item, index)` for every item in a list.
enumerate' :: [a] -> [(a, Int)]
enumerate' xs = zip xs [0 ..]

-- | Transforms a list of pairs to a pair of lists such that `[(a, b)]` becomes `([a], [b])`.
pivotPairs :: [(a, b)] -> ([a], [b])
pivotPairs [] = ([], [])
pivotPairs xs = bimap reverse reverse $ foldl' (\(l, r) (i, j) -> (i : l, j : r)) ([], []) xs

-- | `Int`-typed version of `read`.
readInt :: String -> Int
readInt = read

-- | `Int`-typed version of `readMaybe`.
readMaybeInt :: String -> Maybe Int
readMaybeInt = readMaybe

-- | Strips leading and trailing whitespace from a string.
strip :: String -> String
strip = dropWhileEnd isSpace . dropWhile isSpace
