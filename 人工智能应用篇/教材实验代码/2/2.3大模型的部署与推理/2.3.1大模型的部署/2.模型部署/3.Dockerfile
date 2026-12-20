FROM python:3.9-slim

# 安装依赖
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

# 复制代码文件
COPY app.py .

# 启动服务
CMD ["python", "app.py"]
