To play the game, you must first run the server.

After run 2 instances of main menu. If the server is running you should be able to press the "Start Game" button. 
That will take you to the loading screen. 
When you press the "Start Game" button on the second client the game should start.

If you get an error when pressing the "Start Game" button, you probably didn't start the server.
Otherwise try changing the ip in the "http_network" module.
It should be changed to "http://<YOUR_IP>:9999"


In a crossword, you fill the squares with letters based on the clues. Each letter is a part of 2 clues.
Time stages give free letters to each players, to help the game move along.

The first time stage is in 5 minutes and give 15 free letters. 
If the crossword is too hard in the "http_client" module, the number in line 292, which is the first time stage in seconds, and the number in line 294, which is the number of free letters given, can be changed to help win the game faster.

Once the game ends, click anywhere to return to the main menu and the game can be reset.
