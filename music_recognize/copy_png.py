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

    # 遍历源文件夹中的所有文件和子文件夹
    for root, dirs, files in os.walk(source_folder):
        # 计算当前源文件夹相对于源根文件夹的相对路径
        relative_path = os.path.relpath(root, source_folder)
        # 计算目标文件夹中对应的路径
        target_folder = os.path.join(destination_folder, relative_path)

        # 如果目标文件夹不存在，则创建
        if not os.path.exists(target_folder):
            os.makedirs(target_folder)

        # 遍历当前文件夹中的所有文件
        for file in files:
            # 计算源文件的完整路径
            source_file = os.path.join(root, file)
            # 计算目标文件的完整路径
            target_file = os.path.join(target_folder, file)

            try:
                # 复制文件
                shutil.copy2(source_file, target_file)
                print(f"成功复制文件: {source_file} 到 {target_file}")
            except Exception as e:
                print(f"复制文件 {source_file} 时出错: {e}")

# 指定源文件夹和目标文件夹的路径
source_folder = "D:\毕业设计\music_yolo\乐谱识别\ds2_dense\images"
destination_folder = "node/datasets/images/train"

# 调用函数进行文件复制
copy_files(source_folder, destination_folder)