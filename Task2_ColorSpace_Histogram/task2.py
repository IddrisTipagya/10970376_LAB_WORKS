import cv2
import matplotlib.pyplot as plt

# Load the color image (you may change 'photo.jpg' to your image name)
image = cv2.imread('photo.jpg')

# Convert to Grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Convert to HSV color space
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Convert to LAB color space
lab_image = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

# Display each converted image (for testing)
cv2.imshow('Grayscale Image', gray_image)
cv2.imshow('HSV Image', hsv_image)
cv2.imshow('LAB Image', lab_image)

# Save each converted image
cv2.imwrite('photo_grayscale.jpg', gray_image)
cv2.imwrite('photo_hsv.jpg', hsv_image)
cv2.imwrite('photo_lab.jpg', lab_image)

# Plot and display histogram of grayscale image
plt.figure()
plt.title('Grayscale Histogram')
plt.xlabel('Pixel Value')
plt.ylabel('Frequency')
plt.hist(gray_image.ravel(), bins=256, range=[0, 256])
plt.show()

# Close all OpenCV windows
cv2.waitKey(0)
cv2.destroyAllWindows()
