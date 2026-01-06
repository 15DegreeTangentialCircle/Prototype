#No clue if this will work
#I have no clue how to do this


#Importing a Libraries
import os
import pyautogui
import keyboard
import subprocess

#Defining some base variables changed later
TargetDir = ""
OperationReturnTrue = False
Loop = False
#Main loop (Break if needed)
while True:
    #Define target directory and som other stuff
    TargetDir = input("Input Target Directory: ")

    #Read straight from target file directory
    subprocess.Popen(f'start cmd /k python {TargetDir} > SubprocessReturnPyBLOCK.txt', shell=True)

    #Basic escape
    if keyboard.is_pressed('escape'):
        break