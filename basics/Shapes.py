#Imports all functions from other files.
from Area_Shapes import *
from Volume_Shapes import *
#Creates a function so we can store the code in one 'package'.
def shapes():
    choice = input('Select what you want to calculate. (A for Area/V for Volume)')  
    if choice.upper() == 'A':
        area()
    elif choice.upper() == 'V'
    volume()
#Allows the code to be run.
if __name__=="__main__":
    shapes()