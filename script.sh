#! /bin/bash

mkdir="$(pwd)/images/cards"


for suit in clubs diamonds hearts spades;do
   for type in ace {2..10} jack queen king;do
	  cd "$mkdir/${suit}"
	  wget "https://webisso.github.io/playing-cards/png/${type}_of_${suit}.png"
   done
done
