import matplotlib
matplotlib.use("Agg") #non-interactive backends
import matplotlib as mplcolors
import glob
import os
import tkinter as tk #for user interface
from tkinter import filedialog
from moviepy.video.io.ImageSequenceClip import ImageSequenceClip
#import moviepy.editor as mpy
import numpy as np
from PIL import Image



from matplotlib.colors import LinearSegmentedColormap #for gradient map
from moviepy.editor import ImageSequenceClip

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

def main():
    root = tk.Tk() 
    #open window 
    #title - the title of the window
    initial_image_seq = filedialog.askdirectory(title="Select the folder with your image sequence")

    #https://docs.python.org/3/library/dialog.html
    


#make sure the sequence is in order -- .sort -- accept png, jpg, jpeg?
# just link in sequencing nasa 
    #aurora_480p_images = glob.glob(os.path.join('aurora_480p', '*.jpg'))
    #aurora_480p = sorted(aurora_480p_images)


#accepted_img_extensions = png, jpg, jpeg, tiff

#open list [ ] -- where new images will go 
extensions = [".png", ".jpg", ".jpeg", ".tiff"]
image_files = []
for ext in extensions:
    image_files.extend(glob.glob(os.path.join(initial_image_seq, ext)))
    #https://docs.python.org/3/tutorial/datastructures.html 
image_files.sort()
#make sure images are in correct sequence/order
#resize image sequence w/PIL
   


resolutions = {
    "1":("480p", (854, 480)),
    "2":("720p", (1280, 720)),
    "3":("1080p", (1920, 1080))
}
print("Which resolution would you like?")
 #user option to choose target resolution (480p, 720p, 1880p)
 #for loop and dictionary 


#Gradient Map
#hex codes?
#rbg?
gradient = {
    "1": ("Greyscale", None),
    "2": ("Warm", ["#3D0c02", "#8B1A0A", "#C43A1A"]),
    "3": ("Cool", ["#03060D", "#2D4D59", "#6593A6"])
}

def apply_gradient(greyscale_img, lut):
    #use the 0-255# for the colors
    # Turn image sequence into greyscale
   
    greyscale_array = np.array(greyscale_img, lut)
    RBG_array = lut(greyscale_array)
    return Image.fromarray(RBG_array, mode="RBG")
    # apply gradient map (make optional? or make 2 or three diff maps to choose from)

#list
    #houses = ["GRYFFINDOR","RAVENCLAW","HUFFLEPUFF","SLYTHERIN"]
    #idx = random.randrange(len(houses))
    #return houses[idx]


#Turn resized and gradientmapped image sequence into video w/moviepy
## kind of like in aurora lab 
#   clip = mpy.ImageSequenceClip(aurora_480p, fps=24)
#   clip.write_videofile('aurora_480p.mp4')
#   clip.close()
clip = mpy.ImageSequenceClip(XXX, fps=24)
clip = ImageSequenceClip()
clip.write_videofile()

#make it run thru UI instead of thru VS code terminal?

