module ArgParser where

import Control.Monad (when, unless)
import Data.Data (Data)
import System.Directory (doesFileExist)
import System.Exit (die)

import System.Console.CmdArgs (explicit, name, (&=), program)

data Opts = Opts {
    inputFile :: FilePath
    , part2 :: Bool
} deriving (Show, Data)

parser :: String -> Opts
parser progName = Opts {
    inputFile = "" &= explicit &= name "i"
    , part2 = False &= explicit &= name "2" &= name "part2"
} &= program progName

validate :: Opts -> IO Opts
validate opts = do
    when (null $ inputFile opts) $ die "error: -i/--input-file: value is required"

    inputExists <- doesFileExist $ inputFile opts
    unless inputExists $ die $ "error: -i/--input-file: path does not exist: " ++ inputFile opts

    return opts
