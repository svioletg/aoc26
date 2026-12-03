module Util where

import Text.Read (readMaybe)

-- |Count the number of occurrences of `x` in `xs`.
count :: Eq a => [a] -> a -> Int
count xs x = length . filter (x==) $ xs

-- |`Int`-typed version of `read`.
readInt :: String -> Int
readInt = read

-- |`Int`-typed version of `readMaybe`.
readMaybeInt :: String -> Maybe Int
readMaybeInt = readMaybe
