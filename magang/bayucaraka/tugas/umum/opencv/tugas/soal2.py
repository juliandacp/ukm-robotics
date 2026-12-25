from pathlib import Path

import cv2

ASSETS = Path(__file__).resolve().parent.parent / "assets"
INPUT_PATH = ASSETS / "input" / "soal2.png"
OUTPUT_PATH = ASSETS / "output" / "soal2output.png"

img = cv2.imread(str(INPUT_PATH))
if img is None:
    print("Gambar tidak ditemukan")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

_, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

contours, hierarchy = cv2.findContours(thresh, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)

# Hitung total sisi
total_sisi = 0
for cnt in contours:
    keliling = cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, 0.01 * keliling, True)
    total_sisi += len(approx)

cv2.putText(img, f"{total_sisi}", (20, 130), cv2.FONT_HERSHEY_SIMPLEX, 5, (255, 0, 0), 3)

cv2.imshow("Jumlah Sisi", img)
cv2.imwrite(str(OUTPUT_PATH), img)

cv2.waitKey(0)
cv2.destroyAllWindows()
