import re
import random 
from colorama import Fore, init
init(autoreset=True)

dest={
    'beaches':['maldives,','bali','grace bay','ipanema beach','pink sand beach'],
    'cities':['Tokyo','New York','Paris','Kaduna'],
}
jokes=[
    'What do you call a bee in America?,USB',
    'Why did the computer go to the doctor?,Because it had a virus',
    'Why did the bicycle fall over?,Because it was two-tired',
]

def clean(text):
     return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
     prefernce=input('beaches or cities?')
     prefernce=clean(prefernce)
     if prefernce in dest:
          place=random.choice(dest[prefernce])
          print(f'how about {place}?')
          answer= input('yes or no:reccomend')
          if answer=='yes':
               print(f'great enjoy {place}')
          else:
               print('lets try another place')
               recommend()

def chat (): 
     print('recommend,joke,exit')
     user_input=input('choose one:') 
     user_input=clean(user_input)
     if 'recommend' in user_input:
          recommend()
     elif 'joke' in user_input:
          print(random.choice (jokes))     
     else :
          print('i did not understand')       

chat()                   