import sys
import random
from pyfiglet import Figlet
figlet = Figlet()

f_style = figlet.getFonts()
try:
    if sys.argv[1]=="-f" or sys.argv[1]=="--font":
        style = sys.argv[2]
        if style in f_style:
            figlet.setFont(font=style)
            text_ = input("Input: ")
            print(figlet.renderText(text_))
        else:
            sys.exit("Invalid Usage")
    else:
        sys.exit("Invalid Usage")
except IndexError:
    text_ = input("Input: ")
    style = random.choice(f_style)
    figlet.setFont(font=style)
    print(figlet.renderText(text_))