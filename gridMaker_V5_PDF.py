import os
import sys
import math         # for rounding

try:
    from PIL import Image
except ImportError:
    print("Pillow isn't installed for this Python (" + sys.executable + ").")
    print("Install it with:  python -m pip install -r requirements.txt")
    sys.exit(1)

"""
V5: 12/2/26: same layout as V4 (true 63 x 88 mm cards, centred grid) but only saves a PDF,
one page per 9 cards, sized to the paper. No PNGs.
Asks for the paper size (Letter or A4) when run, then print the PDF at "Actual size" (not "Fit to page").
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

DPI = 300
PAGE_SIZES = {      # inches; picked at the paper prompt
    "LETTER": (8.5, 11),
    "A4":     (210 / 25.4, 297 / 25.4),
}

CARD_MM = (63, 88)  # real MTG card size
PRINTER_FIX_MM = 1.5    # the printer prints cards ~1.5 mm short on every side, so add it back
card_w = round((CARD_MM[0] + 2 * PRINTER_FIX_MM) / 25.4 * DPI)    # 780 px
card_h = round((CARD_MM[1] + 2 * PRINTER_FIX_MM) / 25.4 * DPI)    # 1075 px
gap = 1             # 1 px white line between cards, cut down the middle of it

dirname = "images"
filename_list = []
count=0

##-------------------------------------------------------------
def saveToGrid(filename_list, iteration, pdfPath):
    global count
    new_im = Image.new('RGB', (page_w, page_h), color = (255, 255, 255))

    # fills each column top to bottom, then moves right
    for col in colPos:
        for row in rowPos:
            if count >= len(filename_list):     # last page, out of cards
                break
            name = filename_list[count]
            count+=1
            try:
                im = Image.open(os.path.join(dirname, name))
                print(im.size)
                im = im.resize((card_w, card_h))
                print(im.size)
                # paste expects (x, y) == (col, row)
                new_im.paste(im, (col, row))
            except Exception as e:
                print(lightred + "Skipped " + name + ": " + str(e) + pink)

    # first page starts the PDF, the rest are added on; resolution sets the page to the real paper size
    new_im.save(pdfPath, 'pdf', resolution=DPI, quality=95, append=iteration > 0)



if __name__ == "__main__":

    print(reset, lightcyan, bold)
    print("*******************************************************************************")
    print("Hello!!!")
    print("Welcome to the MTG grid maker: puts 9 cards per page in a 3x3 grid, ready to print and cut out.", reset)
    print("""
HOW TO USE
  1. Install Pillow once:  python -m pip install -r requirements.txt then run:            
        python gridMaker_V5_PDF.py
  2. Put your card images (.jpg / .jpeg / .png) in a folder called 'images' in the same folder as this script.
  3. Run the script, pick the paper you'll print on (Letter or A4) and give the PDF a name.
     It's saved in 'PDF_saves'. Each page holds 9 cards at real MTG size (63 x 88 mm).
     Cards are made 1.5 mm bigger on each side in the PDF because the printer shrinks them by that much.
     Change PRINTER_FIX_MM at the top of the script if yours prints differently.
  4. Print the PDF from Edge or Acrobat with Scale set to "Actual size", on the same paper you picked.
     "Fit to page", or the wrong paper, makes the cards too small.""")

    os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 'images' and output sit next to the script
    if not os.path.isdir(dirname):
        print(lightred)
        print("No 'images' folder found in " + os.getcwd() + ". Make one and put your cards in it.", reset)
        sys.exit(1)

    print(yellow)
    paper = None
    while paper is None:
        answer = input("Paper size? 1 = Letter, 2 = A4 (blank = Letter): ").strip().lower()
        if answer in ("", "1", "l", "letter"):
            paper = "LETTER"
        elif answer in ("2", "a4"):
            paper = "A4"
        else:
            print(lightred + "Type 1 for Letter or 2 for A4." + yellow)

    page_w = round(PAGE_SIZES[paper][0] * DPI)
    page_h = round(PAGE_SIZES[paper][1] * DPI)

    # top-left corner of each card, grid centred on the page
    left = (page_w - (cols * card_w + (cols - 1) * gap)) // 2
    top  = (page_h - (rows * card_h + (rows - 1) * gap)) // 2
    colPos = [left + i * (card_w + gap) for i in range(cols)]
    rowPos = [top  + i * (card_h + gap) for i in range(rows)]

    # no file-type prompt: gather JPG/JPEG/PNG files automatically (case-insensitive)
    pdfName = input("Name the PDF (blank = 'card-grid'): ").strip() or "card-grid"
    pdfName = os.path.basename(os.path.normpath(pdfName))
    if pdfName.lower().endswith(".pdf"):
        pdfName = pdfName[:-4]

    pdfDir = "PDF_saves"
    pdfPath = os.path.join(pdfDir, pdfName + ".pdf")

    if os.path.exists(pdfPath):
        answer = input(lightred + "'" + pdfPath + "' already exists. Replace it? (y/n): " + yellow)
        if answer.strip().lower() != "y":
            print("Cancelled", reset)
            sys.exit()

    for file in os.listdir(dirname):                    # Get list of images
        lower = file.lower()
        if lower.endswith(('.jpg', '.jpeg', '.png')):
            filename_list.append(file)

    if len(filename_list)==0:                           # Check list != 0
        print(lightred)
        print("No image files (.jpg/.jpeg/.png) were found in the 'images' folder." , reset)

    else:                                               # Start doing stuff
        print(lightblue)
        print("Matching files:")
        print(filename_list)
        print(pink)
        numOfItsToDo=math.ceil(len(filename_list)/9)
        print("Number of images: " + str(len(filename_list)), pink)
        print("Number of pages to make: " + str(numOfItsToDo))
        os.makedirs(pdfDir, exist_ok=True)
        for itx in range(numOfItsToDo):                 # Make pages
            saveToGrid(filename_list, itx, pdfPath)

        print(lightgreen)
        print("Saved PDF: " + pdfPath + "  (" + paper + " paper)")
        print("Finished", reset)

