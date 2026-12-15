module Seleccion where

import Data.List (maximumBy)
import Data.Ord (comparing)
import Evento


candidatos :: Int -> [Evento] -> [[Evento]]
candidatos _ []     = [[]]
candidatos h (x:xs) =
  let sin = candidatos h xs
      con = [ x : s | s <- sin
                    , horasSem x + sum (map horasSem s) < h
                    , null s || valorCV x < valorCV (head s) ]
  in sin ++ con

seleccionarDeFlujo :: Int -> Int -> [Evento]
seleccionarDeFlujo n maxHoras
  | null validos = []
  | otherwise    = maximumBy (comparing (sum . map valorCV)) validos
  where
    ventana = take n flujoEventos
    validos = candidatos maxHoras ventana

