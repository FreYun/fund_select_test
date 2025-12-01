# Streamlit Cloud 部署指南

## 🚀 快速部署到Streamlit Cloud

### 步骤1：准备代码

确保以下文件已准备好：
- ✅ `streamlit_app.py` - Streamlit应用主文件
- ✅ `requirements.txt` - Python依赖
- ✅ `.streamlit/config.toml` - Streamlit配置（可选）

### 步骤2：推送到GitHub

1. **初始化Git仓库**（如果还没有）：
```bash
cd "/Users/liyunyue/Downloads/工作资料/东方财富/研究组轮岗/B端机构画像/b端前端"
git init
git add streamlit_app.py requirements.txt .streamlit/
git commit -m "Initial commit: Streamlit app"
```

2. **创建GitHub仓库**：
   - 访问 https://github.com/new
   - 创建新仓库（例如：`market-track-streamlit`）
   - **不要**初始化README、.gitignore或license

3. **推送代码**：
```bash
git remote add origin https://github.com/你的用户名/market-track-streamlit.git
git branch -M main
git push -u origin main
```

### 步骤3：部署到Streamlit Cloud

1. **访问Streamlit Cloud**：
   - 打开 https://share.streamlit.io/
   - 使用GitHub账号登录

2. **新建应用**：
   - 点击 "New app"
   - 选择你的GitHub仓库
   - 选择分支（通常是 `main`）
   - **Main file path**: 输入 `streamlit_app.py`
   - 点击 "Deploy!"

3. **等待部署**：
   - Streamlit会自动安装依赖
   - 部署完成后会显示应用URL（例如：`https://your-app.streamlit.app`）

## 🔧 配置API地址（如果需要）

### 方式1：使用Streamlit Secrets（推荐）

1. **在Streamlit Cloud设置Secrets**：
   - 进入应用设置（Settings）
   - 点击 "Secrets"
   - 添加以下内容：

```toml
API_URL = "https://your-api-server.com/api/market/fund-tracking"
```

2. **代码中会自动读取**：
   - `streamlit_app.py` 已经配置为从 `st.secrets.get("API_URL")` 读取

### 方式2：直接修改代码

如果API地址是固定的，可以直接修改 `streamlit_app.py` 第52行：

```python
api_url = "https://your-api-server.com/api/market/fund-tracking"
```

## 📋 部署检查清单

- [ ] `streamlit_app.py` 文件存在
- [ ] `requirements.txt` 包含所有依赖
- [ ] 代码已推送到GitHub
- [ ] Streamlit Cloud已连接GitHub账号
- [ ] 应用已成功部署
- [ ] API地址已配置（如果需要）

## 🌐 部署后的访问

部署成功后，你会获得一个公开URL，例如：
```
https://your-app-name.streamlit.app
```

任何人都可以通过这个URL访问你的应用！

## 🔄 更新应用

每次你推送代码到GitHub，Streamlit Cloud会自动重新部署：

```bash
git add .
git commit -m "更新数据"
git push
```

## ⚙️ 高级配置

### 自定义域名

1. 在Streamlit Cloud设置中
2. 配置自定义域名
3. 按照提示配置DNS

### 环境变量

在Streamlit Cloud的Secrets中配置：

```toml
API_URL = "https://api.example.com"
DATABASE_URL = "postgresql://..."
API_KEY = "your-secret-key"
```

在代码中使用：
```python
api_url = st.secrets.get("API_URL")
```

## 🐛 常见问题

### Q1: 部署失败？

**检查：**
1. `requirements.txt` 是否包含所有依赖
2. `streamlit_app.py` 是否有语法错误
3. 查看Streamlit Cloud的日志

### Q2: 无法连接API？

**解决：**
1. 确保API服务器允许跨域访问
2. 检查API地址是否正确
3. 如果API在本地，需要使用内网穿透工具

### Q3: 数据不显示？

**检查：**
1. API是否正常返回数据
2. 数据格式是否匹配
3. 查看Streamlit Cloud的日志

## 📝 本地测试

在部署前，建议先在本地测试：

```bash
streamlit run streamlit_app.py
```

访问 `http://localhost:8501` 查看效果。

## 🎯 推荐部署流程

1. ✅ 本地测试通过
2. ✅ 推送到GitHub
3. ✅ 在Streamlit Cloud部署
4. ✅ 配置Secrets（API地址等）
5. ✅ 测试远程访问
6. ✅ 分享URL给他人

## 🔐 安全提示

- 不要在代码中硬编码敏感信息
- 使用Streamlit Secrets存储API密钥
- 如果API需要认证，使用环境变量

## 📞 获取帮助

- Streamlit文档：https://docs.streamlit.io/
- Streamlit Cloud文档：https://docs.streamlit.io/streamlit-community-cloud
- 社区论坛：https://discuss.streamlit.io/

