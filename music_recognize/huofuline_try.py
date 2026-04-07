import cv2
import numpy as np

def detect_sheet_music_lines(image_path):
    # 读取图片
    img = cv2.imread(image_path)
    if img is None:
        print("无法读取图片，请检查图片路径。")
        return

    # 转换为灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 高斯模糊
    blurred = cv2.GaussianBlur(gray, (3, 3), 0)
    # Canny边缘检测
    edges = cv2.Canny(blurred, 50, 150, apertureSize=3)

    # 霍夫直线变换
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=50, minLineLength=100, maxLineGap=10)

    if lines is None:
        print("未检测到直线。")
        return

    # 存储水平直线的 y 坐标
    horizontal_lines = []
    for line in lines:
        x1, y1, x2, y2 = line[0]
        if abs(y1 - y2) < 5:  # 筛选水平直线
            horizontal_lines.append((y1 + y2) // 2)

    horizontal_lines.sort()

    # 寻找可能的五线谱组合
    possible_staves = []
    for i in range(len(horizontal_lines) - 4):
        line_group = horizontal_lines[i:i + 5]
        distances = [line_group[j + 1] - line_group[j] for j in range(4)]
        # 检查间距是否相对均匀
        if max(distances) - min(distances) < 15:
            possible_staves.append(line_group)

    if not possible_staves:
        print("未检测到五线谱。")
        return

    # 计算每个五线谱的线之间的距离
    for idx, stave in enumerate(possible_staves):
        distances = [stave[j + 1] - stave[j] for j in range(4)]
        print(f"第 {idx + 1} 个五线谱的线之间的距离：{distances}")

        # 在图像上绘制检测到的五线谱
        for y in stave:
            cv2.line(img, (0, y), (img.shape[1], y), (0, 0, 255), 2)

    # 显示图片
    cv2.imshow('Detected Staves', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# 直接调用函数并指定图片路径
detect_sheet_music_lines('qinghuaci3.jpg')