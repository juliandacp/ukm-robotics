import cv2
import numpy as np

IMAGE_PATH = "../img/chessboard_1.jpg"
PATTERN_SIZE = (9,6)
SQUARE_SIZE_CM = 2.7

# Load image
img = cv2.imread(IMAGE_PATH)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Temukan corners
ret, corners = cv2.findChessboardCorners(gray, PATTERN_SIZE, None)
if not ret:
    raise ValueError("Tidak menemukan papan catur.")

criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
corners2 = cv2.cornerSubPix(gray, corners, (11,11), (-1,-1), criteria)

# Koordinat dunia nyata
objp = np.zeros((PATTERN_SIZE[0]*PATTERN_SIZE[1],3), np.float32)
objp[:,:2] = np.mgrid[0:PATTERN_SIZE[0],0:PATTERN_SIZE[1]].T.reshape(-1,2)
objp = objp * SQUARE_SIZE_CM

# Kalibrasi kamera
ret, mtx, dist, rvecs, tvecs = cv2.calibrateCamera([objp], [corners2], gray.shape[::-1], None, None)

f_x = mtx[0,0]
f_y = mtx[1,1]
print(f"Focal length horizontal (fx): {f_x:.2f} px")
print(f"Focal length vertical   (fy): {f_y:.2f} px")
