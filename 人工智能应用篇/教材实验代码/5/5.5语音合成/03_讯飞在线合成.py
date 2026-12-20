# -*- coding: utf-8 -*-
# 教材书内页码：205,206,207,208,209
# 整理：将pcm2wav定义置于调用之前；恢复跨行标识符
import wave

def pcm2wav(pcm_file, wav_file, channels=1, bits=16, sample_rate=16000):
    # 打开PCM文件
    pcmf = open(pcm_file, 'rb')
    pcmdata = pcmf.read()
    pcmf.close()
    # 打开将要写入的WAV文件
    wavfile = wave.open(wav_file, 'wb')
    # 设置声道数
    wavfile.setnchannels(channels)
    # 设置采样位宽
    wavfile.setsampwidth(bits // 8)
    # 设置采样率
    wavfile.setframerate(sample_rate)
    # 写入data部分
    wavfile.writeframes(pcmdata)
    wavfile.close()

# -*- coding:utf-8 -*-
#   author: iflytek
# # # # # # # # # # # #
import websocket
import datetime
import hashlib
import base64
import hmac
import json
from urllib.parse import urlencode
import time
import ssl
from wsgiref.handlers import format_date_time
from datetime import datetime
from time import mktime
import _thread as thread
import os

STATUS_FIRST_FRAME = 0                            # 第一帧的标识
STATUS_CONTINUE_FRAME = 1                         # 中间帧标识
STATUS_LAST_FRAME = 2                             # 最后一帧的标识

class Ws_Param(object):
    # 初始化
    def __init__(self, APPID, APIKey, APISecret, Text):
        self.APPID = APPID
        self.APIKey = APIKey
        self.APISecret = APISecret
        self.Text = Text
        # 公共参数(common)
        self.CommonArgs = {"app_id": self.APPID}
        # 业务参数(business)，更多个性化参数可在官网查看
        self.BusinessArgs = {"aue": "raw", "auf": "audio/L16;rate=16000", "vcn": "xiaoyan", "tte": "utf8"}
        self.Data = {"status": 2, "text": str(base64.b64encode(self.Text. encode('utf-8')), "UTF8")}
        # 使用小语种须使用以下方式，此处的Unicode指的是UTF-16小端的编码方式，即"UTF-16LE""
        # self.Data = {"status": 2, "text": str(base64.b64encode(self.Text. encode('utf-16')), "UTF8")}

    # 生成URL
    def create_url(self):
        url = 'wss://tts-api.xfyun.cn/v2/tts'
        # 生成RFC1123格式的时间戳
        now = datetime.now()
        date = format_date_time(mktime(now.timetuple()))
        # 拼接字符串
        signature_origin = "host: " + "tts-api.xfyun.cn" + "\n"
        signature_origin += "date: " + date + "\n"
        signature_origin += "GET " + "/v2/tts " + "HTTP/1.1"
        # 使用HMAC-SHA256进行加密
        signature_sha = hmac.new(self.APISecret.encode('utf-8'), signature_origin.encode('utf-8'),
                                 digestmod=hashlib.sha256).digest()
        signature_sha = base64.b64encode(signature_sha).decode(encoding='utf-8')

        authorization_origin = "api_key=\"%s\", algorithm=\"%s\", headers=\"%s\", signature=\"%s\"" % (
            self.APIKey, "hmac-sha256", "host date request-line", signature_sha)
        authorization = base64.b64encode(authorization_origin.encode('utf-8')). decode(encoding='utf-8')
        # 将请求的鉴权参数组合为字典
        v = {
            "authorization": authorization,
            "date": date,
            "host": "tts-api.xfyun.cn"
        }
        # 拼接鉴权参数，生成URL
        url = url + '?' + urlencode(v)
        # print("date: ",date)
        # print("v: ",v)
        # 此处打印出建立连接时候的URL,参考本demo的时候可取消上方打印的注释，比对使用 相同参数时生成的URL与自己代码生成的URL是否一致
        # print('websocket url :', url)
        return url

def on_message(ws, message):
    try:
        message = json.loads(message)
        code = message["code"]
        sid = message["sid"]
        if code != 0:
            raise RuntimeError(f'讯飞返回错误码{code}，消息：{message.get("message","")}')
        audio = message["data"]["audio"]
        audio = base64.b64decode(audio)
        status = message["data"]["status"]
        print(message)
        if status == 2:
            print("ws is closed")
            ws.close()
        if code != 0:
            errMsg = message["message"]
            print("sid:%s call error:%s code is:%s" % (sid, errMsg, code))
        else:
            with open('./demo.pcm', 'ab') as f:
                f.write(audio)
    except Exception as e:
        print("receive msg,but parse exception:", e)

# 收到websocket错误的处理
def on_error(ws, error):
    print("### error:", error)

# 收到websocket关闭的处理
def on_close(self,ws,error):
    print("### closed ###")

# 收到websocket连接建立的处理
def on_open(ws):
    def run(*args):
        d = {"common": wsParam.CommonArgs,
             "business": wsParam.BusinessArgs,
             "data": wsParam.Data,
             }
        d = json.dumps(d)
        print("------>开始发送文本数据")
        if os.path.exists('./demo.pcm'):
            os.remove('./demo.pcm')
        ws.send(d)
    thread.start_new_thread(run, ())

if __name__ == "__main__":
    # 测试时在此处正确填写相关信息即可运行
    wsParam = Ws_Param(APPID=os.environ.get('XFYUN_APPID',''), APISecret=os.environ.get('XFYUN_API_SECRET',''),
                       APIKey=os.environ.get('XFYUN_API_KEY',''),
                       Text="随着科技的飞速发展，教育领域也迎来了前所未有的变革。从传 统的课堂教学到线上学习平台，再到虚拟现实和人工智能在教育中的 应用，我们正处在一个教育模式不断演变的时代。本文将探讨未来 教育的一些趋势，以及技术如何与人文相结合，共同塑造一个更加 全面和高效的学习环境。")
    if not all((wsParam.APPID,wsParam.APIKey,wsParam.APISecret)):
        raise RuntimeError('缺少XFYUN_APPID、XFYUN_API_KEY或XFYUN_API_SECRET；可先运行04_讯飞接口本地自检.py')
    websocket.enableTrace(False)
    wsUrl = wsParam.create_url()
    ws = websocket.WebSocketApp(wsUrl, on_message=on_message, on_error=on_error, on_close=on_close)
    ws.on_open = on_open
    ws.run_forever(sslopt={"cert_reqs": ssl.CERT_NONE})

    if not os.path.exists('demo.pcm') or os.path.getsize('demo.pcm')==0:
        raise RuntimeError('未收到有效PCM音频，请检查讯飞服务凭据、权限和返回错误。')
    pcm2wav("demo.pcm", "demo.wav")
