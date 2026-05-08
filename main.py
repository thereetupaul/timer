from email.mime import text
import time
import pyttsx3

def speak(text):
    engine = pyttsx3.init()    #freshing engine each time
    engine.say(text)
    engine.runAndWait()

time_start=int(input("How long do you want to set the time for (in seconds) ? "))
speak("The time is set for " + str(time_start) + " seconds.")



for i in range(time_start,-1,-1):        #range till -1 because we want to include 0 as well

    seconds = i % 60
    minutes = (i // 60) % 60
    hours = (i // 3600) % 24
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")

    if i<=5:
        speak(str(i))


    time.sleep(1)

    if(i==0):
        print("Time's up!")
        speak("Time's up!")
