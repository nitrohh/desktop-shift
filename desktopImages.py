import tkinter as tkinter
from tkinter import *
from PIL import Image, ImageTk

def desktopImage(object, geometryW, geometryH):

    object.overrideredirect(True)                            #The window is not treated as a normal window. It can not be interacted with by normal means...
    object.geometry(f"+{geometryW}+{geometryH}")                         #...Notably, it gets rid of the window properties like the top bar and its presence in the taskbar. NOTE:MAKE SIZE ADJUST TO MONITOR SIZE
    object.lift()
    object.wm_attributes("-topmost", True)
    object.wm_attributes("-transparentcolor", "grey")
    object.wm_attributes("-toolwindow", True)

