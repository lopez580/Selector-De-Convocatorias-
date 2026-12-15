module Evento where

data Evento = Evento { idEv :: Int, horasSem :: Int, valorCV :: Int } deriving (Show, Eq)

flujoEventos :: [Evento]
flujoEventos = [ Evento i (i `mod` 5 + 2) ((i * 11) `mod` 40 + 10) | i <- [1..] ]