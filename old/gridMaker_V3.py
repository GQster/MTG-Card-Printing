from PIL import Image
import os
import math         # for rounding

"""
Took John's improvements and fixed some row/col issues and handling of jpg/png files.
"""

# USE:     print(reset, lightcyan, bold, "bold", reset)   
reset       = '\033[0m'
bold        = '\033[01m'
underline   = '\033[04m'
strikethrough = '\033[09m'
invisible   = '\033[08m'

lightgrey   = '\033[37m'
lightred    = '\033[91m'
lightgreen  = '\033[92m'
yellow      = '\033[93m'
lightblue   = '\033[94m'
pink        = '\033[95m'
lightcyan   = '\033[96m'


cols=3
rows=3
img_w=927
img_h=1307

colPos=[55, 77 + 752, 848 + 752]
rowPos=[55, 77 + 1050, 1146 + 1050]#[1, 553, 1105]

jpgORpng='jpg'
# jpgORpng='png'
dirname = "images"
filename_list = []
count=0

##-------------------------------------------------------------
def mkdir(newDir):
    cwd = os.getcwd()
    target_dir = cwd + '/' + newDir
    if os.path.exists(target_dir):
        pass
    else:
        os.mkdir(target_dir)



def saveToGrid(filename_list, iteration, saveLocation):
    global count, img_w, img_h, rows, cols, rowPos, colPos
    ERROR_RAN_OUT_OF_IMAGES=0
    #creates a new empty image, RGB mode, and size 400 by 400.
    new_im = Image.new('RGB', ((img_w*cols)-304,(img_h*rows)-415), color = (255, 255, 255))

    # count=0
    for col in colPos:
        for row in rowPos:
            try:
                im = Image.open("images/"+filename_list[count]) #opens an image:
                print(im.size)
                new_size = (761, 1058)
                im = im.resize(new_size) #Here I resize my opened image, so it is no bigger than 100,100  
                print(im.size)     
                # paste expects (x, y) == (col, row)
                new_im.paste(im, (col, row))
            except Exception:
                if not ERROR_RAN_OUT_OF_IMAGES:
                    print(lightred)
                    print("Ran out of images")
                    # debug print of exception can be enabled if needed:
                    # print(e)
                ERROR_RAN_OUT_OF_IMAGES=1
            count+=1

    new_im.show()
    new_im.save(saveLocation + "/imageGrid"+str(iteration)+".png", 'png')



if __name__ == "__main__":

    print(reset, lightcyan, bold)
    print("*******************************************************************************")
    print("Hello!!!")
    print("Welcome to the image grid maker where up to 9 images are saved in a 3x3 pattern", reset) 
    print("USAGE: Start this script next to the 'images' folder containing the images")

    print(yellow)
    # no file-type prompt: gather JPG/JPEG/PNG files automatically (case-insensitive)
    newDir = input("Name a folder to save to: ")

    for file in os.listdir(dirname):                    # Get list of images
        lower = file.lower()
        if lower.endswith(('.jpg', '.jpeg', '.png')):
            filename_list.append(file)

    if len(filename_list)==0:                           # Check list != 0
        print(lightred)
        print("No image files (.jpg/.jpeg/.png) were found in the 'images' folder." , reset)
        ERROR_FLAG=1
    
    else:                                               # Start doing stuff
        print(lightblue)
        print("Matching files:")
        print(filename_list)
        print(pink)
        numOfItsToDo=math.ceil(len(filename_list)/9)
        print("Number of images: " + str(len(filename_list)), pink)
        print("Number of grids to make: " + str(numOfItsToDo))
        mkdir(newDir)                                   # Make Dir
        for itx in range(numOfItsToDo):                 # Make img grids
            saveToGrid(filename_list, itx, newDir)

        print(lightgreen)
        print("Finished", reset)





# A4 dimentions: 8.3 x 11.7
    # card percentages:30.1% x 29.91%

# width: 1047 height: 1575
    # TOTAL blank space: 0.8 x 1.2
        # %: 9.64% x 10.3%
            # 102 x 162
            # between cols: 51
            # between rows: 81
    # per card: 366 x 552

    # card sizes:315 x 471

