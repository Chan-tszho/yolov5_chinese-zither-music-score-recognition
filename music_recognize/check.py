import os


def check_files(directory):
    # 遍历目录中的所有文件
    for filename in os.listdir(directory):
        if filename.endswith('.txt'):
            file_path = os.path.join(directory, filename)
            try:
                # 打开并读取文件内容
                with open(file_path, 'r', encoding='utf-8') as file:
                    # 遍历文件的每一行
                    for line_number, line in enumerate(file, 1):
                        # 分割行内容
                        parts = line.strip().split()
                        # 检查行是否包含内容且第一列是否为数字
                        if parts and parts[0].replace('.', '', 1).isdigit():
                            number = float(parts[0])
                            # 检查数字是否大于41
                            if number > 41:
                                print(f"文件: {filename}, 行号: {line_number}")
            except Exception as e:
                print(f"处理文件 {filename} 时出错: {e}")


if __name__ == "__main__":
    # 在这里直接指定要检查的目录路径
    TARGET_DIRECTORY = 'D:\graduate_design\music_yolo\music_recognize//node1\datasets\labels//train'  # 修改为实际的目录路径

    # 检查目录是否存在
    if not os.path.isdir(TARGET_DIRECTORY):
        print(f"错误: 指定的路径 '{TARGET_DIRECTORY}' 不是一个有效的目录")
    else:
        # 调用检查函数
        check_files(TARGET_DIRECTORY)