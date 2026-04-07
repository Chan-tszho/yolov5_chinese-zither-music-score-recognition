for *xyxy, conf, cls in reversed(det):
    x=''
    if save_txt:
        xywh = (xyxy2xywh(torch.tensor(xyxy).view(1, 4)) / gn).view(-1).tolist()   #normalized xywh
        line = (cls, *xywh, conf) if save_conf else (cls, *xywh)   #label format
        with open(f'{txt_path}.txt', 'a') as f:
            f.write(('%g ' * len(line)).rstrip() % line + '\n')

    if save_img or save_crop or view_img:...

    f = open('text.txt' , 'a')

    f.writelines(str(x))
    f.close()