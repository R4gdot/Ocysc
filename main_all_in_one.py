#================------------------To-Do------------------================

# Clean up code     Done
# Add json config   Done
# Add things to custimize  Doing..........
#=======================================================================================================================================

#---Imports

import tkinter as Tk
import json
from pathlib import Path
import sys

#--Read & Write Config

if getattr(sys, "frozen", False):
    APP_DIR = Path(sys.executable).resolve().parent
else:
    APP_DIR = Path(__file__).resolve().parent
CONFIG_PATH = APP_DIR / "config.json"
DEFAULT_CONFIG = {
    "title_name": "Ocysc",
    "height": "700",
    "width": "600",
    "fullscreen": "False",
    "font_size": "24"
}
def load_config() -> dict:
    config = DEFAULT_CONFIG.copy()

    if not CONFIG_PATH.exists():
        CONFIG_PATH.write_text(json.dumps(config, indent=4), encoding="utf-8")
        return config

    try:
        saved = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        CONFIG_PATH.write_text(json.dumps(config, indent=4), encoding="utf-8")
        return config

    if not isinstance(saved, dict):
        CONFIG_PATH.write_text(json.dumps(config, indent=4), encoding="utf-8")
        return config

    needs_repair = set(DEFAULT_CONFIG.keys()) - set(saved.keys())

    if isinstance(saved.get("title_name"), str) and saved["title_name"].strip():
        config["title_name"] = saved["title_name"].strip()
    elif "title_name" in saved:
        needs_repair.add("title_name")

    for key in ("width", "height", "font_size"):
        if key in saved:
            val = str(saved[key]).strip()
            if val.isdigit() and int(val) > 0:
                config[key] = val
            else:
                needs_repair.add(key)

    if "fullscreen" in saved:
        fs = str(saved["fullscreen"]).strip().lower()
        if fs in ("true", "false"):
            config["fullscreen"] = fs.capitalize()
        else:
            needs_repair.add("fullscreen")

    if needs_repair:
        CONFIG_PATH.write_text(json.dumps(config, indent=4), encoding="utf-8")

    return config
config = load_config()

#---Var Setup

calstring = []
x = config["width"]
y = config["height"]
title_name = config["title_name"]
fullscreen = config["fullscreen"]
Text_Size = config["font_size"]

#---define function

def add_1_string(x):
    global calstring
    calstring.append(x)
    print(calstring)
    display.config(text="".join(calstring))
def calculate():
    try:
        expression = "".join(calstring)
        result = eval(expression)
        display.config(text=result)
        r_clear()
    except:
        display.config(text="Error")
        r_clear()
def r_clear():
    global calstring
    calstring = []
def clear():
    global calstring
    calstring = []
    display.config(text="")

#---Setup Window

window = Tk.Tk()
window.geometry(f'{x}x{y}')
window.title(title_name)
if fullscreen == "True":
    window.attributes("-fullscreen", True)
window.columnconfigure((0,1,2,3), 
                       weight=1, 
                       uniform ='a')
window.rowconfigure((0,1,2,3,4), 
                    weight=1, 
                    uniform='a')

#---Numpad

#--Setup(subpart of numpad)

numpad_1 = Tk.Button(window, 
                     text="1", 
                     command= lambda: add_1_string("1"),
                     font=("Arial", Text_Size))  
numpad_2 = Tk.Button(window, 
                     text="2", 
                     command= lambda: add_1_string("2"),
                     font=("Arial", Text_Size)) 
numpad_3 = Tk.Button(window, 
                     text="3", 
                     command= lambda: add_1_string("3"),
                     font=("Arial", Text_Size)) 
numpad_4 = Tk.Button(window, 
                     text="4", 
                     command= lambda: add_1_string("4"),
                     font=("Arial", Text_Size)) 
numpad_5 = Tk.Button(window, 
                     text="5", 
                     command= lambda: add_1_string("5"),
                     font=("Arial", Text_Size)) 
numpad_6 = Tk.Button(window, 
                     text="6", 
                     command= lambda: add_1_string("6"),
                     font=("Arial", Text_Size)) 
numpad_7 = Tk.Button(window, 
                     text="7", 
                     command= lambda: add_1_string("7"),
                     font=("Arial", Text_Size)) 
numpad_8 = Tk.Button(window, 
                     text="8", 
                     command= lambda: add_1_string("8"),
                     font=("Arial", Text_Size)) 
numpad_9 = Tk.Button(window, 
                     text="9", 
                     command= lambda: add_1_string("9"),
                     font=("Arial", Text_Size)) 
numpad_0 = Tk.Button(window, 
                     text="0", 
                     command= lambda: add_1_string("0"),
                     font=("Arial", Text_Size)) 

#--Placement(subpart of numpad)

numpad_1.grid(row=1, 
              column=0, 
              sticky= "nsew")
numpad_2.grid(row=1, 
              column=1, 
              sticky= "nsew")
numpad_3.grid(row=1, 
              column=2, 
              sticky= "nsew")
numpad_4.grid(row=2, 
              column=0, 
              sticky= "nsew")
numpad_5.grid(row=2, 
              column=1, 
              sticky= "nsew")
numpad_6.grid(row=2, 
              column=2,
              sticky= "nsew")
numpad_7.grid(row=3, 
              column=0, 
              sticky= "nsew")
numpad_8.grid(row=3, 
              column=1, 
              sticky= "nsew")
numpad_9.grid(row=3, 
              column=2, 
              sticky= "nsew")
numpad_0.grid(row=4, 
              column=1, 
              sticky= "nsew")

#---Oprators

#--Setup(subpart of oprators)

oprator_add = Tk.Button(window, 
                        text="+", 
                        command= lambda: add_1_string("+"),
                        font=("Arial", Text_Size))
oprator_sub = Tk.Button(window, 
                        text="-", 
                        command= lambda: add_1_string("-"),
                        font=("Arial", Text_Size))
oprator_mul = Tk.Button(window, 
                        text="x", 
                        command= lambda: add_1_string("*"),
                        font=("Arial", Text_Size))
oprator_div = Tk.Button(window, 
                        text="/", 
                        command= lambda: add_1_string("/"),
                        font=("Arial", Text_Size))

#--Placement(subpart of oprators)

oprator_add.grid(row=1, 
                 column=3, 
                 sticky= "nsew")
oprator_sub.grid(row=2, 
                 column=3, 
                 sticky= "nsew")
oprator_mul.grid(row=3, 
                 column=3, 
                 sticky= "nsew")
oprator_div.grid(row=4, 
                 column=3, 
                 sticky= "nsew")

#---Display

display = Tk.Label(window, 
                   text="", 
                   font=("Arial", 28))
display.grid(row=0, 
             column=0, 
             columnspan=4, 
             sticky="nsew")
equals = Tk.Button(window, 
                   text="=",
                   command=calculate,
                   font=("Arial", Text_Size))

#---Equal and Clear

equals.grid(row=4, 
            column=2, 
            sticky="nsew")
clear_button = Tk.Button(window, 
                         text="Clear",
                         command=clear,
                         font=("Arial", Text_Size))
clear_button.grid(row=4, 
                  column=0, 
                  sticky="nsew")

#---End

window.mainloop()
