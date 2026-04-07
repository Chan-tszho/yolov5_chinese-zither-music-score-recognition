import cv2
import numpy as np

def detect_musical_staff(image_path):
    # 读取图像
    image = cv2.imread(image_path)
    if image is None:
        print("无法读取图像，请检查图像路径。")
        return

    # 转换为灰度图像
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 边缘检测
    edges = cv2.Canny(gray, 50, 150, apertureSize=3)

    # 霍夫直线检测
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=100, minLineLength=100, maxLineGap=10)

    if lines is not None:
        horizontal_lines = []
        # 筛选出水平直线
        for line in lines:
            x1, y1, x2, y2 = line[0]
            if abs(y1 - y2) < 5:  # 认为垂直距离小于 5 像素的为水平直线
                horizontal_lines.append([x1, y1, x2, y2])

        # 根据 y 坐标对水平直线进行排序
        horizontal_lines.sort(key=lambda line: line[1])

        # 筛选出符合五线谱间距的直线组
        staff_lines = []
        i = 0
        while i < len(horizontal_lines) - 4:
            y_diffs = [horizontal_lines[i + j + 1][1] - horizontal_lines[i + j][1] for j in range(4)]
            # 检查间距是否相近
            if all(abs(y_diffs[j] - y_diffs[j + 1]) < 5 for j in range(3)):
                staff_lines.extend(horizontal_lines[i:i + 5])
                i += 5
            else:
                i += 1

        # 绘制五线谱直线
        for line in staff_lines:
            x1, y1, x2, y2 = line
            cv2.line(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

    # 显示结果
    cv2.imshow('Detected Lines', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    image_path = 'qinghuaci3.jpg'  # 请替换为实际的五线谱图片路径
    detect_musical_staff(image_path)
