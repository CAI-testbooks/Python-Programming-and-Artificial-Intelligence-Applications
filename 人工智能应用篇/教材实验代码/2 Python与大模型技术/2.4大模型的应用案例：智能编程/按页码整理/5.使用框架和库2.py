# 创建一个简单的Flask Web应用，返回当前时间

from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def current_time():
    return {"time": datetime.now().isoformat()}

if __name__ == '__main__':
    app.run(debug=True)
