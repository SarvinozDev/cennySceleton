import cv2
import numpy as np
from skimage.morphology import skeletonize

img = cv2.imread("img_2.png", 0)
blur = cv2.GaussianBlur(img, (5,5), 1.4)
canny = cv2.Canny(blur, 50, 100)

binary = canny > 0
skeleton = skeletonize(binary)

skeleton_img = np.ones_like(img, dtype=np.uint8) * 255
skeleton_img[skeleton == 1] = 0

cv2.imshow("Canny", canny)
cv2.imshow("Skeleton", skeleton_img)

cv2.waitKey(0)
cv2.destroyAllWindows()
