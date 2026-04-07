#旧的detect文件部分，储存一下
''' x1 = int(xyxy[0].item())
                            y1 = int(xyxy[1].item())
                            x2 = int(xyxy[2].item())
                            y2 = int(xyxy[3].item())
                            class_index = cls  # 获取属性
                            object_name = names[int(cls)]
                            y = 0.5 * (y1 + y2)
                            print('bounding box is', y)
                            h=y-a
                            a=y
                            if -200<h<-150:
                                x=' t '
                            elif -150<h<-100:
                                x=' s '
                            elif -100<h<-50:
                                x=' r '
                            elif -50<h<0:
                                x=' q '
                            elif 0<h<50:
                                x=' a '
                            elif 50<h<100:
                                x=' b '
                            elif 100<h<150:
                                x=' c '
                            elif 150<h<200:
                                x=' d '
                            elif 200<h<250:
                                x=' e '
                            elif 250<h<300:
                                x=' f '
                            elif 300<h<350:
                                x=' g '
                            elif 350<h<400:
                                x=' h '
                            elif 400<h<450:
                                x=' i '
                            elif 450<h<500:
                                x=' j '
                            elif 500<h<550:
                                x=' k '
                            elif 550<h<600:
                                x=' l '
                            elif 600<h<650:
                                x=' m '
                            elif 650<h<700:
                                x=' n '
                            if 0<h<50:
                                x='a'
                            if 50<h<100:
                                x ='b'
                            if 100<h<150:
                                x ='c'
                            if 150<h<200:
                                x ='d'
                            if 200<h<250:
                                x='e'
                            if 250<h<300:
                                x ='f'
                            if 300<h<350:
                                x ='g'
                            if 350<h<400:
                                x='h'
                            if 400<h<450:
                                x ='i'
                            if 450<h<500:
                                x ='j'
                            if 500<h<550:
                                x ='k'
                            if 550<h<600:
                                x ='l'
                            if 600<h<650:
                                x ='m'
                            if 650<h<700:
                                x ='n'
                            if 700<h<750:
                                x ='o'
                            if 750<h<800:
                                x ='p'
                            if 800<h<850:
                                x ='q'
                            if 850<h<900:
                                x ='r'
                            if 900<h<950:
                                x ='s'
                            if 950<h<1000:
                                x ='t'
                            if 1000<h<1100:
                                x ='u'
                            if 1100<h<1200:
                                x ='v'

                            if -50<h<0:
                                x='A'
                            if -100<h<-50:
                                x='B'
                            if -150<h<-100:
                                x='C'
                            if -200<h<-150:
                                x='D'
                            if -250<h<-200:
                                x='E'
                            if -300<h<-250:
                                x='F'
                            if -350<h<-300:
                                x='G'
                            if -400<h<-350:
                                x='H'
                            if -450<h<-400:
                                x='I'
                            if -500<h<-450:
                                x='J'
                            if -550<h<-500:
                                x='K'
                            if -600<h<-550:
                                x='L'
                            if -650<h<-600:
                                x='M'
                            if -700<h<-650:
                                x='N'
                            if -750<h<-700:
                                x='O'
                            if -800<h<-750:
                                x='P'
                            if -850<h<-800:
                                x='Q'
                            if -900<h<-850:
                                x='R'
                            if -1000<h<-900:
                                x='S'
                            if -1100<h<-1000:
                                x='T'
                            if -1200<h<-1100:
                                x='U'    '''
'''f = open('./recognize_text.txt' , 'a')

 f.writelines(str(x))
 f.close()''