import os
from time import sleep
lyrics_file = "lyrics.txt"

def processTxt():
    with open(lyrics_file,'r') as file:
        result=file.read()
        result=result.split(',')
    for x in result:
        for y in range(len(x)):
            if(x[y].isdigit()):pass
            else:print(x[y],end='',flush=True)
            sleep(0.1)
        print('')
        sleep(int(x[len(x)-1])) if x[len(x)-1].isdigit() else sleep(0.85)
processTxt()