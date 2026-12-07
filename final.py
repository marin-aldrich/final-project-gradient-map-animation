from PIL import Image
import glob
import os
#import moviepy.editor as mpy
import tkinter as tk #for user interface
from tkinter import filedialog
import numpy as np 
import matplotlib
matplotlib.use("Agg") #non-interactive backends
import matplotlib as mplcolors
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

    initial_image_seq = filedialog.askdirectory()

#make sure the sequence is in order -- .sort -- accept png, jpg, jpeg?
# just link in sequencing nasa 
    #aurora_480p_images = glob.glob(os.path.join('aurora_480p', '*.jpg'))
    #aurora_480p = sorted(aurora_480p_images)


#accepted_img_extensions = png, jpg, jpeg, tiff

#open list [ ] -- where new images will go 
image_files = []

#resize image sequence w/PIL
    #user option to choose target resolution (480p, 720p, 1880p)

#Gradient Map
def apply_gradient():
    #use the 0-255# for the colors
    # Turn image sequence into greyscale
    greyscale_img = 
    # apply gradient map (make optional? or make 2 or three diff maps to choose from)

#Turn resized and gradientmapped image sequence into video w/moviepy
## kind of like in aurora lab 
#   clip = mpy.ImageSequenceClip(aurora_480p, fps=24)
#   clip.write_videofile('aurora_480p.mp4')
#   clip.close()

clip = ImageSequenceClip()
clip.write_videofile()

#make it run thru UI instead of thru VS code terminal?

