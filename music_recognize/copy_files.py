import os
import shutil

def copy_files(source_folder, destination_folder):
    # 检查源文件夹是否存在
    if not os.path.exists(source_folder):
        print(f"源文件夹 {source_folder} 不存在。")
        return

    # 检查目标文件夹是否存在，如果不存在则创建
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    try:
        # 遍历源文件夹中的所有文件和子文件夹
        for root, dirs, files in os.walk(source_folder):
            for file in files:
                # 构建源文件的完整路径
                source_file_path = os.path.join(root, file)
                # 构建目标文件的完整路径
                destination_file_path = os.path.join(destination_folder, file)
                # 复制文件
                shutil.copy2(source_file_path, destination_file_path)
        print("文件复制完成。")
    except Exception as e:
        print(f"复制过程中出现错误: {e}")

# 指定源文件夹和目标文件夹的路径
source_folder = "1111111"
destination_folder = "node/datasets/labels/train"

# 调用函数进行文件复制
copy_files(source_folder, destination_folder)