# README.txt

## Description
This program is designed to process two images: a foreground image and a background image. The goal is to remove the green color from the foreground image (like in a green screen effect) and replace it with the background image. The program uses OpenCV to perform color-based masking and image manipulation.

The steps performed by the program are:
1. Read an image and background image.
2. Detect the green color range in the image using HSV color space.
3. Apply a mask to remove the green parts of the image.
4. Replace the green area with the background image.
5. Display and save the final result.


## Explanation of `main()` and `if __name__ == "__main__":`

###def main():
The main() function contains the core logic of the program, such as reading files, processing images, and displaying results. It's a good way to organize code.

###if __name__ == "__main__":
This check ensures that the code inside main() runs only when the script is executed directly, not when it's imported as a module. This is important for code reusability.
## Environment

### OS Requirements:
- This program is developed and tested on **Windows 11 home**

### Software Requirements:
- Python 3.x (Tested with Python 3.10.7)
- OpenCV (`opencv-python`)
- NumPy
- Matplotlib


How to Run Your Program
1) Install the necessary Python libraries.
2) To run you need :
    img_filename  - some image with green screen
    bk_filename - image of background
    ofilename - output filename 

Run the program:

> python program_name.py img_filename bk_filename ofilename 
The program will:

example:
> python bg.py img/input.jpg img/backgr.jpg  img/out.jpg 
