module ArgParser where

import Control.Monad (unless, when)
import Data.Data (Data)
import GHC.Clock (getMonotonicTimeNSec)
import GHC.IO (evaluate)
import System.Console.CmdArgs (cmdArgs, explicit, name, program, (&=))
import System.Directory (doesFileExist)
import System.Exit (die)
import System.IO (getContents', readFile', stderr)
import Text.Printf (hPrintf)
import Util (strip)

data Opts = Opts
  { inputFile :: FilePath,
    part2 :: Bool
  }
  deriving (Show, Data)

parser :: String -> Opts
parser progName =
  Opts
    { inputFile = "" &= explicit &= name "i",
      part2 = False &= explicit &= name "2" &= name "part2"
    }
    &= program progName

validate :: Opts -> IO Opts
validate opts = do
  when (null $ inputFile opts) $ die "error: -i/--input-file: value is required"

  inputExists <- doesFileExist' $ inputFile opts
  unless inputExists $ die $ "error: -i/--input-file: path does not exist: " ++ inputFile opts

  return opts
  where
    doesFileExist' fp
      | fp == "-" = return True -- Allow "-" for stdin, handled in main'
      | otherwise = doesFileExist fp

main' :: (Show a) => String -> (String -> a) -> (String -> a) -> IO ()
main' progName p1Solver p2Solver = do
  args <- cmdArgs (ArgParser.parser progName) >>= ArgParser.validate
  let fp = ArgParser.inputFile args
  let doPart2 = ArgParser.part2 args

  puzzle <- case fp of
    "-" -> strip <$> getContents'
    _ -> strip <$> readFile' fp
  let solve = if doPart2 then p2Solver else p1Solver

  ta <- getMonotonicTimeNSec
  answer <- evaluate $ solve puzzle
  tb <- getMonotonicTimeNSec

  print answer

  let durationNs = fromIntegral $ tb - ta :: Integer
  let duration = (fromIntegral durationNs :: Double) / 1e9
  hPrintf stderr "info: took %.6fs (%dns)\n" duration durationNs
