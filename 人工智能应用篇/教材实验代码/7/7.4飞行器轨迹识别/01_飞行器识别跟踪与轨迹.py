# -*- coding: utf-8 -*-
# 教材p266—269；使用CC0公开飞机视频替代craft.mp4；不是原书视频，算法保留。
import os,csv
import cv2
import numpy as np
import matplotlib.pyplot as plt
cap=cv2.VideoCapture('craft.mp4')
if not cap.isOpened():raise FileNotFoundError('无法打开craft.mp4')
backSub=cv2.createBackgroundSubtractorMOG2()
trajectory=[]
fixed_width=180
fixed_height=90
headless=os.environ.get('BOOK_HEADLESS','0')=='1'
fps=cap.get(cv2.CAP_PROP_FPS) or 25
width=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH));height=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
writer=cv2.VideoWriter('tracking_result.mp4',cv2.VideoWriter_fourcc(*'mp4v'),fps,(width,height))
frames=0
try:
    while cap.isOpened():
        ret,frame=cap.read()
        if not ret:break
        frames+=1
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        fg_mask=backSub.apply(gray)
        contours,_=cv2.findContours(fg_mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            if cv2.contourArea(contour)<850:continue
            M=cv2.moments(contour)
            if M['m00']==0:continue
            center_x=int(M['m10']/M['m00']);center_y=int(M['m01']/M['m00'])
            x1=center_x-fixed_width//2;y1=center_y-fixed_height//2
            x2=center_x+fixed_width//2;y2=center_y+fixed_height//2
            cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)
            cv2.circle(frame,(center_x,center_y),5,(0,0,255),-1)
            trajectory.append((center_x,center_y))
        writer.write(frame)
        if not headless:
            cv2.imshow('Frame',frame)
            if cv2.waitKey(30)&0xFF==ord('q'):break
finally:
    cap.release();writer.release();cv2.destroyAllWindows()
with open('trajectory.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f);w.writerow(['x','y']);w.writerows(trajectory)
if trajectory:
    x,y=zip(*trajectory)
    plt.plot(x,y,marker='o');plt.ylabel('Y Coordinate');plt.xlabel('X Coordinate')
    plt.title('Craft Trajectory');plt.grid();plt.savefig('trajectory.png')
    if not headless:plt.show()
else:print('No trajectory data available.')
print('实际处理帧数：',frames,'轨迹点数：',len(trajectory))
assert frames>0,'未实际解码视频'
