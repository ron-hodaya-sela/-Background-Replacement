import sys
import cv2
import numpy as np
import matplotlib.pyplot as plt


def main():
    # Check if the correct number of arguments were passed (3 arguments: image file, background file, and output file)
    if len(sys.argv) != 4:
        print("Usage: python program_name.py img_filename bk_filename ofilename")
        sys.exit(1)

    # Assign arguments to variables
    img_filename = sys.argv[1]
    bk_filename = sys.argv[2]
    ofilename = sys.argv[3]

    # Read the input image in color
    imgColor = cv2.imread(img_filename, cv2.IMREAD_COLOR)
    if imgColor is None:
        print('Error in reading the file')
        sys.exit(1)

    # Convert the input image to HSV color space
    hsv = cv2.cvtColor(imgColor, cv2.COLOR_BGR2HSV)

    # Define green color in BGR format and convert it to HSV for comparison
    green = np.uint8([[[0, 255, 0]]])
    hsv_green = cv2.cvtColor(green, cv2.COLOR_BGR2HSV)

    # Convert the green color from HSV to RGB for display purposes
    green_RGB = cv2.cvtColor(hsv_green, cv2.COLOR_HSV2RGB)

    # Display the green color in RGB
    plt.subplot(111)
    plt.imshow(green_RGB)
    plt.title('Green')
    plt.show()

    # Define the HSV range for green color (lower and upper bounds)
    lower_green = np.array([35, 50, 50])  # Lower bound of green
    upper_green = np.array([95, 255, 255])  # Upper bound of green

    # Create a mask for all pixels within the green range
    mask_green = cv2.inRange(hsv, lower_green, upper_green)

    # Invert the mask to filter out the green areas from the original image
    result = cv2.bitwise_or(imgColor, imgColor, mask=cv2.bitwise_not(mask_green))

    # Read the background image
    background_img = cv2.imread(bk_filename, cv2.IMREAD_COLOR)
    if background_img is None:
        print('Error in reading the background file')
        sys.exit(1)

    # Resize the background image to match the size of the input image
    background_img = cv2.resize(background_img, (imgColor.shape[1], imgColor.shape[0]))

    # Apply the green mask on the background image to retain only the green areas
    background_result = cv2.bitwise_and(background_img, background_img, mask=mask_green)

    # Display the original image
    plt.subplot(121)
    plt.imshow(cv2.cvtColor(imgColor, cv2.COLOR_BGR2RGB))
    plt.title('Original Image')

    # Display the green mask
    plt.subplot(122)
    plt.imshow(mask_green, cmap='gray')
    plt.title('Mask (Green)')

    # Show the results so far
    plt.show()

    # Display the background with the green mask
    plt.subplot(122)
    plt.imshow(cv2.cvtColor(background_result, cv2.COLOR_BGR2RGB))
    plt.title('Background + Mask Image')

    # Display the filtered image
    plt.subplot(121)
    plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    plt.title('Filtered Image')
    plt.show()

    # Combine the filtered image and background image to create the final result
    final_result = cv2.add(result, background_result)

    # Display the final result
    plt.subplot(111)
    plt.imshow(cv2.cvtColor(final_result, cv2.COLOR_BGR2RGB))
    plt.title('Final Result')
    plt.show()

    # Save the final result to the specified output file
    cv2.imwrite(ofilename, final_result)
    print(f"Output saved to {ofilename}")

# Check if the script is being run directly
if __name__ == "__main__":
    main()
