# opencv_basics.py
import cv2
import numpy as np

print("=== OpenCV 기본 개념 실습 ===\n")

# 1. 이미지 = 숫자 배열
print("1. 이미지는 숫자 배열입니다")
gray = np.array([
    [0, 127, 255],
    [64, 128, 192]
], dtype=np.uint8)
print(f"흑백 이미지 배열:\n{gray}")
print(f"Shape: {gray.shape}")  # (2, 3) = 높이 2, 너비 3
print(f"Dtype: {gray.dtype}\n")

# 2. BGR vs RGB
print("2. OpenCV는 BGR 순서를 사용합니다")
# 파란색 픽셀 (BGR)
blue_bgr = np.array([[[255, 0, 0]]], dtype=np.uint8)
print(f"파란색 (BGR): {blue_bgr[0, 0]}")

# 빨간색 픽셀 (BGR)
red_bgr = np.array([[[0, 0, 255]]], dtype=np.uint8)
print(f"빨간색 (BGR): {red_bgr[0, 0]}\n")

# 3. 컬러 이미지 생성
print("3. 컬러 이미지 생성")
height, width = 100, 200
blank = np.zeros((height, width, 3), dtype=np.uint8)
print(f"빈 이미지 Shape: {blank.shape}")  # (100, 200, 3)
print(f"빈 이미지 크기: {blank.size} pixels")  # 100 * 200 * 3 = 60000

# 파란색으로 채우기
blue_img = blank.copy()
blue_img[:, :] = [255, 0, 0]  # BGR
cv2.imwrite('basic_blue.jpg', blue_img)
print("파란색 이미지 저장: basic_blue.jpg")

# 빨간색으로 채우기
red_img = blank.copy()
red_img[:, :] = [0, 0, 255]  # BGR
cv2.imwrite('basic_red.jpg', red_img)
print("빨간색 이미지 저장: basic_red.jpg")

# 초록색으로 채우기
green_img = blank.copy()
green_img[:, :] = [0, 255, 0]  # BGR
cv2.imwrite('basic_green.jpg', green_img)
print("초록색 이미지 저장: basic_green.jpg\n")

# 4. 픽셀 좌표계
print("4. 픽셀 좌표계 (y, x) 순서")
img = np.zeros((5, 5, 3), dtype=np.uint8)
# (2, 3) 위치를 흰색으로
img[2, 3] = [255, 255, 255]
print("(y=2, x=3) 픽셀을 흰색으로 설정")
print(f"해당 픽셀 값: {img[2, 3]}\n")

print("기본 개념 실습 완료! ✅")