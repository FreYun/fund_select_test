# Streamlit 部署方案（无需GitHub）

由于GitHub连接问题，这里提供几种替代部署方案：

## 方案一：直接上传文件到Streamlit Cloud（推荐）

### 步骤1：准备文件

确保以下文件准备好：
- `streamlit_app.py`
- `requirements.txt`
- `.streamlit/config.toml`（可选）

### 步骤2：使用Streamlit Cloud的Web界面

1. 访问 https://share.streamlit.io/
2. 登录账号
3. 点击 "New app"
4. 选择 "Upload files" 或 "Deploy from files"
5. 上传以下文件：
   - `streamlit_app.py`
   - `requirements.txt`
   - `.streamlit/config.toml`（如果有）

### 步骤3：部署

点击 "Deploy!" 即可

---

## 方案二：使用Gitee（国内Git托管）

### 步骤1：创建Gitee仓库

1. 访问 https://gitee.com/
2. 创建新仓库

### 步骤2：推送代码

```bash
git remote set-url origin https://gitee.com/你的用户名/仓库名.git
git push -u origin main
```

### 步骤3：在Streamlit Cloud连接Gitee

注意：Streamlit Cloud主要支持GitHub，但你可以：
- 使用GitHub镜像Gitee仓库
- 或使用其他部署方式

---

## 方案三：使用Streamlit Community Cloud（支持GitLab）

如果GitHub不可用，可以考虑：
1. 使用GitLab（https://gitlab.com/）
2. Streamlit Community Cloud支持GitLab

---

## 方案四：本地部署并分享（最简单）

### 使用内网穿透工具

#### 使用ngrok（推荐）

1. **安装ngrok**：
   - 访问 https://ngrok.com/
   - 注册账号并下载
   - 或使用：`brew install ngrok`（Mac）

2. **启动Streamlit**：
```bash
streamlit run streamlit_app.py
```

3. **启动ngrok**：
```bash
ngrok http 8501
```

4. **获取公开URL**：
   ngrok会提供一个公开URL，例如：
   ```
   https://abc123.ngrok.io
   ```
   这个URL可以分享给任何人访问！

#### 使用其他内网穿透工具

- **frp**：https://github.com/fatedier/frp
- **花生壳**：https://hsk.oray.com/
- **ZeroTier**：https://www.zerotier.com/

---

## 方案五：部署到云服务器

### 使用阿里云/腾讯云/AWS等

1. **购买云服务器**
2. **安装依赖**：
```bash
pip install streamlit plotly pandas requests
```

3. **上传文件**：
```bash
scp streamlit_app.py user@server:/path/to/app/
scp requirements.txt user@server:/path/to/app/
```

4. **启动服务**：
```bash
streamlit run streamlit_app.py --server.port 8501 --server.address 0.0.0.0
```

5. **配置防火墙**：开放8501端口

6. **访问**：`http://服务器IP:8501`

---

## 方案六：打包发送（适合内部使用）

如果只是给同事或小范围使用：

1. **创建部署包**：
```bash
# 创建目录
mkdir streamlit-deploy
cd streamlit-deploy

# 复制文件
cp ../streamlit_app.py .
cp ../requirements.txt .

# 创建启动脚本
cat > start.sh << 'EOF'
#!/bin/bash
pip install -r requirements.txt
streamlit run streamlit_app.py
EOF
chmod +x start.sh

# 打包
cd ..
zip -r streamlit-deploy.zip streamlit-deploy/
```

2. **发送给对方**，对方解压后运行：
```bash
cd streamlit-deploy
./start.sh
```

---

## 🎯 推荐方案

**如果网络允许**：
- 方案一：直接上传到Streamlit Cloud（最简单）

**如果GitHub不可用**：
- 方案四：使用ngrok内网穿透（快速，免费）

**如果需要长期稳定**：
- 方案五：部署到云服务器

---

## 快速使用ngrok（推荐）

### 安装和启动

```bash
# 1. 安装ngrok（如果还没有）
# Mac: brew install ngrok
# 或从 https://ngrok.com/download 下载

# 2. 启动Streamlit（在一个终端）
streamlit run streamlit_app.py

# 3. 启动ngrok（在另一个终端）
ngrok http 8501
```

### 获取公开URL

ngrok会显示类似这样的信息：
```
Forwarding  https://abc123.ngrok.io -> http://localhost:8501
```

这个 `https://abc123.ngrok.io` 就是你的公开URL，可以分享给任何人！

### 注意事项

- 免费版ngrok的URL每次启动都会变化
- 付费版可以固定域名
- 免费版有连接数限制

---

## 需要帮助？

告诉我你想使用哪个方案，我可以提供更详细的步骤！

