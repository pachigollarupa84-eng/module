#***Difference betwen module libraries and pakage***

#**Modules** - 1.a module in python is a single python file it consists python code
#2.it typically consist of functions , classes and attributes and variables that can be used in other python scripts or programs
#3.examples of modules include math.py, random.py or mymodule.py

#**Package** - 1. a package in python is a directory containingone or more python modules and an __init__.py file
#2.the __int__.py file can be empty or contain initialization code for the package
#3. examples of packages include numpy,pandas or django

#**Libraries** - 1.libraries can consists of multiple modles and packages, organied to serve a particular pourpose or domain
#2.example of library such as request, numpy, pandas, and matplotlib

#** NOTE - every python file is a module and import is a keyword and every python file is saved internally with variable name as __main__
 

#modules
'''def greetings(name):
    print("welcome ", name)'''

'''a=int(input("a value"))
b=int(input("b value"))
print("the sum is ", a+b)'''

'''details={"Idno":[10,20,30],
         "Names":["rupa","glory","mahima"],
         "Marks":[89,90,98]}'''

'''if __name__=="__main__":
    a=[10,23,34,56,75,90]
    #a.append("Code")
    a.extend("code")
    #a.extend(["code"])
    print(a)'''

'''def dummy():
    if __name__=="__main__":
        print("This program is run as script")
    else:
        print("This program is run as module")
dummy()'''

#Module
#1.math module - for calculations 
'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,2))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(6.7)) 
print(math.ceil(0.4))
print(math.floor(4.9))
print(math.factorial(2))
print(math.factorial(120))
print(pi)  #error '''


#from keyword usage
'''from math import pi,sqrt,log
print(pi)
print(sqrt(2))
print(log(20))'''

#2.system module - sys module 
'''import sys
print(sys.path)  #cheking path
for i in sys.path:  #to remove list and for one by one print
    print(i)
print(sys.version)   #cheking version'''

#3.os module - to interact with os
'''import os
print(os.path)
print(os.getcwd())  #curremy working directory
print(os.listdir())
print(os.mkdir("june24"))
print(os.chdir("C:\\Users\\pachi\CrossDevice\Downloads>"))
print(os.listdir())'''

#4.random module - To generate random number in python, randint function is used this function is defined in random module
#python defines a set of functions that are used to generate or manuipulate random numbers through the random module
#otps generatin, games of ludo, verification code

#random module - it cant display without .sample()
'''import random
a=random.sample(range(10,50),10)
print(a)'''

'''import random
a=random(range(10,50),10)   #error
print(a)'''

#randint() - only single number will display
'''import random
a=random.randint(10,50)
print(a)'''

'''import random
a=random.randint(20,50)
print(a)'''

#choice()  - it will display within the taken list only
'''import random
a=[10,20,30,40,50]
b=random.choice(a)
print(b)'''

'''import random
a=[11,22,33,44,55]
b=random.choice(a)
print(b)'''

#Task - ludo dice
'''import random
a=int(input("Enter the roll of Dice: "))
b=[1,2,3,4,5,6]
c=random.choice(b)
option="Select the option 1.Yes 2.No"
if option==1:
    for i in 1:
        print("You have another choice")
        continue
elif option==2:
    print("Stop")
else:
    print("Invalid number")'''

'''import random
n=int(input("Enter the roll of Dice: "))
for i in range(n):
    dice=random.choice([1,2,3,4,5,6])
    print("Dice Number is: ",dice)
    ch=int(input("1.yes / 2.No  Enter your choice"))
    if ch==1:
        print("chance")
    elif ch==2:
        print("End game")
        break'''
    
'''import random
while True:
    input("enter the roll of dice")  #with user input
    a=random.randint(1,6)
    print(a)
    option=input("roll again? (yes/no)")
    if option=="yes":
        continue
    elif option=="no":
        break
    else:
        print(" Invalid option")'''

'''import random
while True:
    a=random.randint(1,6) #without user input
    print(a)
    option=input("roll again? (yes/no)")
    if option=="yes":
        continue
    elif option=="no":
        break
    else:
        print(" Invalid option")'''

#calender module  
'''import calendar   #with providing single month in year
year=2026
month=6
print(calendar.month(year,month))'''

'''import calendar
year=2026
print(calendar.calendar(year))#module.attribute'''

'''import calendar        #taking user input of year and month
year=int(input("Enter the year: "))
month=int(input("Enter the month: "))
print(calendar.month(year,month))'''

#from keyword - a time you can use multiple module at a time
#date & time
'''from datetime import date  #display only date
a=date.today()  #no have date.tommorow()
print(a)'''

'''import datetime   #date with time
a=datetime.datetime.now()
print(a)'''

#epoch time - calculating seconds from january
# epoch time converion - local time conversion - human readable converion
'''import time  #epoch time converion
a=time.time()
print(a)'''

'''import time    #local time converion
a=time.time() 
b=time.localtime(a)
print(b)'''

'''import time    #human readable conversion
a=time.time()
b=time.localtime(a)
print(f"Today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")'''

'''import time    #human readable conversion-2
a=time.time()
b=time.localtime(a)
print(f"Today date is {b.tm_mday}/{b.tm_mon}/{b.tm_year}")'''

'''import time    #human readable conversion  hours,min,sec
a=time.time()
b=time.localtime(a)
print(f"Time is {b.tm_hour}-{b.tm_min}-{b.tm_sec}")'''


'''import time    #human readable conversion - day calculating wothh 365
a=time.time()
b=time.localtime(a)
print(f"Day is {b.tm_yday}-{b.tm_mday}-{b.tm_isdst}")'''

#Task to print rand(10) and skip 2 numbers inside that random numbers
'''import random
import time
for i in range(10):
    a=random.randint(1,9)
    print(a)
    time.sleep(2)  # skip the elements '''

#error handling 
'''1. Syntax error - compilation error
    2. Runtime error - during execution time - value,name error
    3. Logical error - error in logic (it can't visible)  '''
#1.Syntax error
'''for i in range(10):  #correct code
    print(i)'''

'''for i in range(10)
    print(i)'''
    
'''for i in range(10)
    print(i'''

'''for i in range(10):
print(i)'''

'''for i in range(10:
    print(i)'''
#2.Runtime error
'''a=int(input("Enter a value"))   #taking float value instead of int or 20/0 or taking string instead of int 
b=int(input("Enter b value"))
print(a//b)'''

#logical error
'''a=10   #correct code
if a>5:
    print("True")'''

'''a=10    
if a<5:  #false statement so logic is error
    print("True")'''

#exception handling -exception ni stop chesi msg laga display chesthadhi
'''1.try - Instructions from we are expecting the exception(error)
2.except- Exception is raised in try block, it will be handle by this block - handling try block errors in except
3.else - it is optional(no exception)
4.finally - (always handles) right or wrong'''

'''while True:
    a=int(input("Enter a value"))
    b=int(input("Enter b value"))
    try:
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends...")'''

'''while True:
    try:
        a=int(input("Enter a value"))
        b=int(input("Enter b value"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends...")'''























