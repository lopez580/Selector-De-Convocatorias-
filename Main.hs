module Main where

import System.Environment (getArgs)
import Evento
import Seleccion

main :: IO ()
main = do
  [n, h] <- map read <$> getArgs
  let r = seleccionarDeFlujo n h
  mapM_ (\e -> putStrLn (unwords (map show [idEv e, horasSem e, valorCV e]))) r