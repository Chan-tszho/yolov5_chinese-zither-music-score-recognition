target_class_staff = 205
target_class_yinfu = 45
staff_list = []  # 用于存储识别出的五线谱信息

# 先收集所有五线谱信息
for *xyxy, conf, cls in reversed(det):
    c = int(cls)
    if c == target_class_staff:
        x1, y1, x2, y2 = map(int, xyxy)
        staff_info = {
            'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
            'mid_y': (y1 + y2) / 2,  # 五线谱垂直中点
            'height': y2 - y1  # 五线谱高度
        }
        staff_list.append(staff_info)
        print(f"类别{target_class_staff}的目标：左上角（{x1},{y1}），右下角（{x2},{y2}）")

# 再处理音符，判断其所属五线谱和类别
for *xyxy, conf, cls in reversed(det):
    c = int(cls)
    label = names[c] if hide_conf else f"{names[c]}"
    confidence = float(conf)
    confidence_str = f"{confidence:.2f}"

    if c == target_class_yinfu:
        x1, y1, x2, y2 = map(int, xyxy)
        note_mid_y = (y1 + y2) / 2  # 音符垂直中点

        # 判断音符属于哪个五线谱
        belonging_staff = None
        min_vertical_distance = float('inf')
        for staff in staff_list:
            # 计算音符与五线谱在x方向上的重叠度
            x_overlap = min(x2, staff['x2']) - max(x1, staff['x1'])
            if x_overlap > 0:  # 有x方向重叠
                vertical_distance = abs(note_mid_y - staff['mid_y'])
                if vertical_distance < min_vertical_distance:
                    min_vertical_distance = vertical_distance
                    belonging_staff = staff

        if belonging_staff:
            # 计算音符在五线谱中的相对位置
            relative_position = (note_mid_y - belonging_staff['y1']) / belonging_staff['height']
            # 将五线谱高度分为十份
            position_category = int(relative_position * 10)
            if position_category < 0:
                position_category = 0
            elif position_category > 9:
                position_category = 9

            # 为音符添加位置类别标签
            new_label = f"{label}_位置{position_category}"
            print(f"音符类别：{new_label}，所属五线谱左上角（{belonging_staff['x1']},{belonging_staff['y1']}）")

            # 更新绘制的标签
            if save_img or view_img:
                label = None if hide_labels else new_label

    # 保存CSV和TXT文件的代码
    if save_csv:
        write_to_csv(p.name, label, confidence_str)

    if save_txt:  # 写入文件
        if save_format == 0:
            coords = (
                (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()
            )  # 归一化xywh
        else:
            coords = (torch.tensor(xyxy).view(1, 4) / gn).view(-1).tolist()  # xyxy
        line = (cls, *coords, conf) if save_conf else (cls, *coords)  # 标签格式
        with open(f"{txt_path}.txt", "a") as f:
            f.write(("%g " * len(line)).rstrip() % line + "\n")

    # 添加边界框到图像
    if save_img or save_crop or view_img:
        c = int(cls)
        label = None if hide_labels else (names[c] if hide_conf else f"{names[c]} {conf:.2f}")
        annotator.box_label(xyxy, label, color=colors(c, True))

    # 保存裁剪图像
    if save_crop:
        save_one_box(xyxy, imc, file=save_dir / "crops" / names[c] / f"{p.stem}.jpg", BGR=True)