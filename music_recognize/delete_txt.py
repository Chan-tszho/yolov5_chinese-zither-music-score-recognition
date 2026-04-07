import os

def delete_txt_files(folder_path):
    # 检查文件夹是否存在
    if not os.path.exists(folder_path):
        print(f"文件夹 {folder_path} 不存在。")
        return

    # 遍历文件夹中的所有文件和子文件夹
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            # 检查文件扩展名是否为 .txt
            if file.endswith('.txt'):
                file_path = os.path.join(root, file)
                try:
                    # 删除 .txt 文件
                    os.remove(file_path)
                    print(f"已删除文件: {file_path}")
                except Exception as e:
                    print(f"删除文件 {file_path} 时出错: {e}")

# 指定要处理的文件夹路径
folder_path = '1111111'
delete_txt_files(folder_path)