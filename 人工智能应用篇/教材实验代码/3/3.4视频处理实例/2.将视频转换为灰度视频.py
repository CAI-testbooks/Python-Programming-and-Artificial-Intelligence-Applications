import os

import cv2

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)

# 加载视频
input_video_path = 'videos/input_video.mp4'      # 输入视频的路径
cap = cv2.VideoCapture(input_video_path)         # 打开输入视频
if not cap.isOpened():
    raise FileNotFoundError("无法打开视频：" + input_video_path)

# 获取视频的帧率和尺寸
frame_rate = cap.get(cv2.CAP_PROP_FPS)
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# 设置输出视频的编码格式
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output_gray_video.avi', fourcc, frame_rate,
                      (frame_width, frame_height), isColor=False)

# 处理每一帧
frame_num = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    # 转换为灰度图像
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # 将灰度帧写入输出视频
    out.write(gray_frame)
    frame_num += 1

# 释放资源
cap.release()
out.release()
cv2.destroyAllWindows()

print("共处理 %d 帧，已保存 output_gray_video.avi" % frame_num)
