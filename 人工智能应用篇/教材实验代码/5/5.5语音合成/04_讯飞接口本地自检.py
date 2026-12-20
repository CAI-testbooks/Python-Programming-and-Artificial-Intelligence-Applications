import importlib.util,json,base64,wave,urllib.parse
from pathlib import Path
p=Path(__file__).with_name('03_讯飞在线合成.py')
spec=importlib.util.spec_from_file_location('xfyun_sample',p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
params=m.Ws_Param(APPID='local-test',APIKey='local-test',APISecret='local-test',Text='你好')
u=urllib.parse.urlparse(params.create_url());query=urllib.parse.parse_qs(u.query)
assert u.hostname=='tts-api.xfyun.cn'
auth=base64.b64decode(query['authorization'][0]).decode()
assert 'signature=' in auth and query['host'][0]==u.hostname
class LocalSocket:
    closed=False
    def close(self):self.closed=True
sock=LocalSocket()
# 本地模拟一条格式合法的服务响应，仅检验回调与PCM转换，不向公网发送。
old=Path('demo.pcm');backup=old.read_bytes() if old.exists() else None
try:
    if old.exists():old.unlink()
    pcm=b'\x00\x00'*1600
    m.on_message(sock,json.dumps({'code':0,'sid':'local-test','data':{'audio':base64.b64encode(pcm).decode(),'status':2}}))
    assert sock.closed and old.read_bytes()==pcm
    m.pcm2wav('demo.pcm','接口自检.wav')
    with wave.open('接口自检.wav') as f:assert f.getnframes()==1600 and f.getframerate()==16000
finally:
    if backup is not None:old.write_bytes(backup)
    elif old.exists():old.unlink()
print('PASS：鉴权字段、响应解析、PCM写入、WAV转换本地自检；未调用真实讯飞服务。')
