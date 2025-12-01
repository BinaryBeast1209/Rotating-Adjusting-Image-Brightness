import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("image.jpg")
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

h, w = rgb.shape[:2]
M = cv2.getRotationMatrix2D((w//2, h//2), 45, 1.0)
rotated = cv2.warpAffine(rgb, M, (w, h))

brightness = 50
bright = cv2.convertScaleAbs(rgb, alpha=1.0, beta=brightness)

plt.figure(figsize=(10, 6))

plt.subplot(1, 3, 1)
plt.title("Original")
plt.imshow(rgb)
plt.axis("off")

plt.subplot(1, 3, 2)
plt.title("Rotated 45°")
plt.imshow(rotated)
plt.axis("off")

plt.subplot(1, 3, 3)
plt.title("Brightness +50")
plt.imshow(bright)
plt.axis("off")

plt.tight_layout()
plt.show()
