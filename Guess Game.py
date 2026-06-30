import random
random.randint(1,100)
Jackpot=random.randint(1,100)
a=int(input("Guess The Number"))
count=1
while Jackpot!=a:
   if(Jackpot>a):
     print("Guess Higher")
   else:
     print("Guess Lower")
   a=int(input("Guess Again"))  
   count+=1  
     
print("you guess correctly")
print("you took",count,"attempt")
   
