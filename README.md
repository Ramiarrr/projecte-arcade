- En aquest projecte fem una màquina àrcade feta en Python. Tens un menú on pots triar entre dos jocs: Pedra, Paper, Tisora contra un robot i Endevinar el Número. Quan acabes un joc, tornes al menú i pots seguir jugant fins que decideixis sortir.

- Com funciona main.py

- És el fitxer que s'executa i el que mostra el menú. Té un bucle que no s'atura fins que tries sortir, així quan acabes un joc tornes al menú sense que el programa es tanqui. Escrius 1 o 2 per jugar, S per sortir, i si escrius qualsevol altra cosa t'avisa que l'opció no és correcta i t'ho torna a demanar.

- Com funciona jocs.py
- Pedra, Paper, Tisora

- Primer tries el mode: el primer a arribar a 3 victòries o al millor de 5 rondes. Després, a cada ronda escrius pedra, paper o tisora i el robot en tria una a l'atzar. El joc compara les dues jugades, diu qui guanya la ronda o si hi ha empat i t'ensenya el marcador. Quan algú arriba al límit de victòries o s'acaben les rondes, s'anuncia el guanyador de la partida i tornes al menú.

- Endevinar el Número

- El programa pensa un número entre 1 i 100 i tu has d'encertar-lo. A cada intent et diu si t'has passat ("Massa alt") o t'has quedat curt ("Massa baix"). Quan l'endevines, et felicita i et diu quants intents has necessitat. Si escrius alguna cosa que no és un número, simplement t'ho torna a demanar.

- Com funciona robot.py

- És l'oponent de Pedra, Paper, Tisora i ve donat amb la plantilla. Conté un robot que, cada cop que li toca jugar, tria a l'atzar entre "pedra", "paper" i "tisora" i li ho diu al joc.