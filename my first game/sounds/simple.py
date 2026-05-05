import random
from playsound import playsound
import os

sound= [{"name":"cat","answer":"cat"}, {"name":"dog","answer":"dog"}, {"name":"bird","answer":"bird"},
       {"name":"paper","answer":"paper",},{"name":"writing","answer":"writing"}]

randomSound=random.choice(sound)

file = os.path.join(r"C:\Users\alhar\OneDrive\Desktop\python projects\sounds", randomSound['answer'] + '.mp3')
playsound(file)



while(True):
       
    user_input=input("What's the sound ?, Enter your answer ! ")
    if user_input.lower()==randomSound['answer']:
      print("Correct !")
      break

    else:
      print("ops ! try again !")   
      continue 









