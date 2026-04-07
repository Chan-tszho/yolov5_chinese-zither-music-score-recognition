import json
import os

def read_json_file(file_path):
    """
    读取 JSON 文件
    :param file_path: JSON 文件路径
    :return: 解析后的 JSON 数据
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def generate_category_mapping(categories):
    """
    生成类别映射，为每个类别分配一个唯一的整数 ID
    :param categories: 类别信息
    :return: 类别 ID 映射字典
    """
    category_id_mapping = {}
    index = 0
    for cat_id, cat_info in categories.items():
        category_id_mapping[cat_id] = index
        index += 1
    return category_id_mapping

def convert_bbox_to_yolo(bbox, img_width, img_height):
    """
    将边界框从 [x_min, y_min, x_max, y_max] 格式转换为 YOLO 格式 [center_x, center_y, width, height]
    :param bbox: 边界框信息
    :param img_width: 图像宽度
    :param img_height: 图像高度
    :return: YOLO 格式的边界框信息
    """
    x_min, y_min, x_max, y_max = bbox
    center_x = (x_min + x_max) / (2 * img_width)
    center_y = (y_min + y_max) / (2 * img_height)
    width = (x_max - x_min) / img_width
    height = (y_max - y_min) / img_height
    return center_x, center_y, width, height

def generate_yolo_annotations(data, category_id_mapping, output_dir):
    """
    生成 YOLO 格式的标注文件
    :param data: JSON 数据
    :param category_id_mapping: 类别 ID 映射字典
    :param output_dir: 输出目录
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for image in data['images']:
        img_filename = image['filename']
        img_width = image['width']
        img_height = image['height']
        ann_ids = image['ann_ids']

        # 去掉文件扩展名，得到文件名
        txt_filename = os.path.splitext(img_filename)[0] + '.txt'
        txt_file_path = os.path.join(output_dir, txt_filename)

        with open(txt_file_path, 'w', encoding='utf-8') as f:
            for ann_id in ann_ids:
                annotation = data['annotations'][ann_id]
                cat_ids = annotation['cat_id']
                a_bbox = annotation['a_bbox']

                for cat_id in cat_ids:
                    if cat_id not in category_id_mapping:
                        print(f"Warning: cat_id {cat_id} not found in category mapping. Skipping...")
                        continue
                    yolo_cat_id = category_id_mapping[cat_id]
                    center_x, center_y, width, height = convert_bbox_to_yolo(a_bbox, img_width, img_height)
                    line = f"{yolo_cat_id} {center_x} {center_y} {width} {height}\n"
                    f.write(line)

def main(json_file_path, output_dir):
    """
    主函数，完成数据转换
    :param json_file_path: JSON 文件路径
    :param output_dir: 输出目录
    """
    data = read_json_file(json_file_path)
    category_id_mapping = generate_category_mapping(data['categories'])
    generate_yolo_annotations(data, category_id_mapping, output_dir)

# 示例调用
json_file_path = 'node/datasets/labels/train/deepscores_train.json'
output_dir = '1111111'
main(json_file_path, output_dir)