FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 先复制依赖文件，利用 Docker 缓存层
COPY requirements.txt .

# 安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目代码
COPY . .

# Railway 会通过动态 PORT 环境变量分配端口
# 我们让 uvicorn 监听 0.0.0.0:PORT
CMD uvicorn server:app --host 0.0.0.0 --port $PORT