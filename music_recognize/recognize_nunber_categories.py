import json


def get_category_info(json_file_path):
    try:
        # 打开并读取 JSON 文件
        with open(json_file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
        # 检查是否存在 categories 字段
        if 'categories' in data:
            categories = data['categories']
            category_count = len(categories)
            print(f"JSON 文件中共有 {category_count} 个分类。")
            # 对分类进行编号并输出信息
            for index, (category_id, category_info) in enumerate(categories.items()):
                category_name = category_info.get('name', '未知名称')
                print(f"{index}: {category_name}")
            return category_count
        else:
            print("JSON 文件中没有 'categories' 字段。")
            return 0
    except FileNotFoundError:
        print(f"未找到指定的 JSON 文件: {json_file_path}")
        return 0
    except json.JSONDecodeError:
        print("无法正确解析 JSON 文件。")
        return 0


# 示例调用
json_file_path = 'deepscores_train.json'
get_category_info(json_file_path)