'''import cv2
import numpy as np

img = cv2.imread('qinghuaci1.jpg')
img2 = img.copy()
img = cv2.GaussianBlur(img, (3, 3), 0)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 50, 150, apertureSize=3)

lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 30, 500, 30)

for line in lines:
    x1 = line[0][0]
    y1 = line[0][1]
    x2 = line[0][2]
    y2 = line[0][3]
    cv2.line(img2, (x1, y1), (x2, y2), (0, 255, 0), 2)

cv2.imshow('edges', img2)
cv2.waitKey(0)
print(lines)

yline0 = line[0][0]'''

import cv2
import numpy as np

# 读取图片
img = cv2.imread('qinghuaci3.jpg')

img2 = img.copy()
# 高斯模糊
img = cv2.GaussianBlur(img, (3, 3), 0)
# 转换为灰度图
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# Canny边缘检测
edges = cv2.Canny(gray, 50, 150, apertureSize=3)

# 霍夫直线变换
lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 30, 500, 30)

if lines is not None:
    for line in lines:
        x1 = line[0][0]
        y1 = line[0][1]
        x2 = line[0][2]
        y2 = line[0][3]
        cv2.line(img2, (x1, y1), (x2, y2), (0, 255, 0), 2)

# 显示图片
cv2.imshow('edges', img2)
cv2.waitKey(0)
print(lines)

yline0 = line[0][0]

cv2.destroyAllWindows()
