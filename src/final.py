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
    initial_image_seq = filedialog.askdirectory(title="Select the folder with your image sequence")
    
    
 
    extensions = ["*.png", "*.jpg", "*.jpeg", "*.tiff"]
    image_files = []
    for ext in extensions:
        image_files.extend(glob.glob(os.path.join(initial_image_seq, ext))) 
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
            grey = resize.convert("L")

            if lut is not None:
                final_img = apply_gradient(grey, lut)
            else:
                final_img = grey.convert("RGB")

            processd_images.append(np.array(final_img))

    output_file = f"output_{resolution_label}.mp4"
    output_file_path = os.path.join(initial_image_seq, output_file)


    clip = ImageSequenceClip(processd_images, fps=24)
    clip.write_videofile(output_file_path)
    print("Video Complete!")
   

if __name__ == "__main__":
    main()
