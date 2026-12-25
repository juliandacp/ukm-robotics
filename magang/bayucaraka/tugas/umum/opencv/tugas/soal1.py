from pathlib import Path

import cv2
import numpy as np

ASSETS = Path(__file__).resolve().parent.parent / "assets"
INPUT_PATH = ASSETS / "input" / "soal1.png"
OUTPUT_PATH = ASSETS / "output" / "soal1output.png"

img = cv2.imread(str(INPUT_PATH))
if img is None:
    print("Gambar tidak ditemukan")
    exit()

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Warna
lower_red = np.array([0, 180, 80])
upper_red = np.array([9, 255, 255])

lower_orange = np.array([10, 150, 80])
upper_orange = np.array([19, 255, 255])

lower_yellow = np.array([20, 150, 80])
upper_yellow = np.array([34, 255, 255])

lower_green = np.array([35, 150, 80])
upper_green = np.array([85, 255, 255])

# Mask
mask_red = cv2.inRange(hsv, lower_red, upper_red)
mask_orange = cv2.inRange(hsv, lower_orange, upper_orange)
mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)
mask_green = cv2.inRange(hsv, lower_green, upper_green)


# Bounding Box
def draw_bbox(mask, color, output_img, label):
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cnt = max(contours, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(cnt)
    cv2.rectangle(output_img, (x, y), (x + w, y + h), color, 2)
    cv2.putText(output_img, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)


bbox_img = img.copy()

draw_bbox(mask_red, (0, 0, 255), bbox_img, "Merah")
draw_bbox(mask_orange, (0, 165, 255), bbox_img, "Oranye")
draw_bbox(mask_yellow, (0, 255, 255), bbox_img, "Kuning")
draw_bbox(mask_green, (0, 255, 0), bbox_img, "Hijau")

cv2.imshow("Bounding Box Paprika", bbox_img)
cv2.imwrite(str(OUTPUT_PATH), bbox_img)

cv2.waitKey(0)
cv2.destroyAllWindows()
