import json

# 读取JSON文件
def json_to_txt(json_file_path, txt_file_path):
    # 打开并读取JSON文件
    with open(json_file_path, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)

    # 将数据写入TXT文件
    with open(txt_file_path, 'w', encoding='utf-8') as txt_file:
        # 如果数据是字典或列表，将其转换为格式化的字符串
        txt_content = json.dumps(data, ensure_ascii=False, indent=4)
        txt_file.write(txt_content)


# 使用示例
json_file_path = 'node/datasets/labels/train/deepscores_train.json'
txt_file_path = 'node/datasets/labels/train/deepscores_train_1.txt'
json_to_txt(json_file_path, txt_file_path)