import matplotlib
matplotlib.use("Agg") #non-interactive backends
import matplotlib.colors as mcolors
#from matplotlib.colors import LinearSegmentedColormap #for gradient map
import glob
import os
import tkinter as tk #for user interface
from tkinter import filedialog
#from moviepy.editor import ImageSequenceClip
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
    "3":("1080p", (1920, 1080)),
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
    cmap = mcolors.LinearSegmentedColormap.from_list("gradient", color, N=256)
    lut = (cmap(np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)
    return lut

def apply_gradient(greyscale_img, lut):
    greyscale_array = np.array(greyscale_img)
    RGB_array = lut[greyscale_array]
    return Image.fromarray(RGB_array, mode="RGB")




def main():
    root = tk.Tk() 
    root.withdraw()
    #open window 
    #title - the title of the window
    initial_image_seq = filedialog.askdirectory(title="Select the folder with your image sequence")
    #https://docs.python.org/3/library/dialog.html
    
#open list [ ] -- where new images will go 
    extensions = ["*.png", "*.jpg", "*.jpeg", "*.tiff"]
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
    gradient_label, gradient_color = gradient.get(choose_gradient, gradient["1"])

    lut = create_lut(gradient_color) if gradient_color else None

    processd_images = []
    for i, path in enumerate(image_files):
        with Image.open(path) as img:
            resize = img.resize(chosen_size, Image.Resampling.LANCZOS)
            #https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Resampling.LANCZOS
            grey = resize.convert("L")

            if lut is not None:
                final_img = apply_gradient(grey, lut)
            else:
                final_img = grey.convert("RGB")

            processd_images.append(np.array(final_img))

    output_file = f"output_{resolution_label}.mp4"
    output_file_path = os.path.join(initial_image_seq, output_file)


    #clip = mpy.ImageSequenceClip(XXX, fps=24)
    clip = ImageSequenceClip(processd_images, fps=24)
    clip.write_videofile(output_file_path)
    print("Video Complete!")
   

if __name__ == "__main__":
    main()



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

