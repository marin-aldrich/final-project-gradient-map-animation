import matplotlib
matplotlib.use("Agg") #non-interactive backends
import matplotlib as mplcolors
from matplotlib.colors import LinearSegmentedColormap #for gradient map
import glob
import os
import tkinter as tk #for user interface
from tkinter import filedialog
from moviepy.editor import ImageSequenceClip
from moviepy.video.io.ImageSequenceClip import ImageSequenceClip
#import moviepy.editor as mpy
import numpy as np
from PIL import Image


#docs and links for easy access
    #https://pillow.readthedocs.io/en/stable/reference/Image.html
    #https://matplotlib.org/stable/index.html
    #https://matplotlib.org/stable/users/explain/figure/backends.html <<<AGG filter
    #https://docs.python.org/3/library/glob.html
    #https://docs.python.org/3/library/os.html
    #https://docs.python.org/3/library/tkinter.html
    #https://zulko.github.io/moviepy/reference/reference/moviepy.video.io.ImageSequenceClip.html#module-moviepy.video.io.ImageSequenceClip
    #https://docs.python.org/3/builtins/functions.html#enumerate
    #https://pillow.readthedocs.io/en/stable/reference/ImageFilter.html
    #https://stackoverflow.com/questions/71581267/apply-a-color-map-gradient-map-to-an-image-using-python




#pick folder of image sequences from files/finder
    #dont want to have to import specific folder into repository to get it to work
    #use tkinter
    #https://docs.python.org/3/library/tkinter.html 

#tkinter notes 

    #need a root window object for tk

    #tkinter.filedialog.askdirectory(**options)
        #Prompt the user to select a directory, 
        # and return its path as a string, 
        # or an empty string if the dialog is 
        # cancelled. Additional keyword option: 
        # mustexist - if true, the user may only select 
        # an existing directory (false by default)

#dictionaries 
resolutions = {
    "1":("480p", (854, 480)),
    "2":("720p", (1280, 720)),
    "3":("1080p", (1920, 1080))
}

gradient = {
    "1": ("Greyscale", None),
    "2": ("Warm", ["#3D0c02", "#8B1A0A", "#C43A1A"]),
    "3": ("Cool", ["#03060D", "#2D4D59", "#6593A6"])
}


#https://numpy.org/doc/stable/user/basics.types.html
#https://numpy.org/doc/stable/reference/generated/numpy.linspace.html
#inserted create lut from test code
def create_lut(color):
    cmap = mplcolors.LinearSegmentedColormap.from_list("gradient", color, N=255)
    lut = (cmap(np.linspace(0, 1, 255))[:, :3] * 255).astype(np.unit8)


def apply_gradient(greyscale_img, lut):
    #use the 0-255# for the colors
    greyscale_array = np.array(greyscale_img, lut)
    RBG_array = lut[greyscale_array]
    return Image.fromarray(RBG_array, mode="RBG")




def main():
    root = tk.Tk() 
    #open window 
    #title - the title of the window
    initial_image_seq = filedialog.askdirectory(title="Select the folder with your image sequence")
    #https://docs.python.org/3/library/dialog.html
    
#open list [ ] -- where new images will go 
    extensions = [".png", ".jpg", ".jpeg", ".tiff"]
    image_files = []
    for ext in extensions:
        image_files.extend(glob.glob(os.path.join(initial_image_seq, ext)))
    #https://docs.python.org/3/tutorial/datastructures.html 
    image_files.sort()

    print("Which resolution would you like? ")
    for key, (label, dimensions) in resolutions.items():
        print(f" {key}: {label} ({dimensions[0]}x{dimensions[1]})")
    chosen_resolution = input("Select Resolution by entering 1, 2, or 3: ").strip()
    resolution_label, chosen_size = resolutions.get(chosen_resolution, resolutions["2"])

print("Which color map would you like? ")
for key, (label, _) in gradient.items():
    print(f" {key}: {label}")
    choose_gradient = input("Slect colors by entering 1, 2, or 3:").strip()
    gradient_label, graident_color = gradient.get(choose_gradient, gradient["1"])

processd_images = []
for i, path in enumerate(image_files):
    with Image.open(path) as img:
        resize = img.resize(chosen_size, Image.Resampling.LANCZOS)
        #https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Resampling.LANCZOS
        grey = resized.convert("L")
        
    clip = mpy.ImageSequenceClip(XXX, fps=24)
    clip = ImageSequenceClip()
    clip.write_videofile()
   




#list
    #houses = ["GRYFFINDOR","RAVENCLAW","HUFFLEPUFF","SLYTHERIN"]
    #idx = random.randrange(len(houses))
    #return houses[idx]


#Turn resized and gradientmapped image sequence into video w/moviepy
## kind of like in aurora lab 
#   clip = mpy.ImageSequenceClip(aurora_480p, fps=24)
#   clip.write_videofile('aurora_480p.mp4')
#   clip.close()


#make it run thru UI instead of thru VS code terminal?

