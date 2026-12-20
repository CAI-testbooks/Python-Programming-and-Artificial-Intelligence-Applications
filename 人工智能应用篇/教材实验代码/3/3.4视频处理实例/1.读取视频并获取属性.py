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
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print("帧率 FPS：", frame_rate)
print("分辨率：%d × %d" % (frame_width, frame_height))
print("总帧数：", frame_count)

cap.release()
