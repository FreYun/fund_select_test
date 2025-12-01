# Streamlit Cloud 快速部署指南

## 🚀 3步部署到Streamlit Cloud

### 步骤1：推送到GitHub

```bash
# 初始化Git（如果还没有）
git init

# 添加文件
git add streamlit_app.py requirements.txt .streamlit/

# 提交
git commit -m "Initial commit: Streamlit app"

# 在GitHub创建新仓库，然后：
git remote add origin https://github.com/你的用户名/仓库名.git
git branch -M main
git push -u origin main
```

### 步骤2：部署到Streamlit Cloud

1. 访问 https://share.streamlit.io/
2. 使用GitHub账号登录
3. 点击 "New app"
4. 选择你的仓库和分支
5. **Main file path**: `streamlit_app.py`
6. 点击 "Deploy!"

### 步骤3：配置API地址（可选）

如果需要连接API：

1. 在Streamlit Cloud应用设置中
2. 点击 "Secrets"
3. 添加：
```toml
API_URL = "https://your-api-server.com/api/market/fund-tracking"
```

## ✅ 完成！

部署成功后，你会得到一个公开URL，例如：
```
https://your-app-name.streamlit.app
```

任何人都可以通过这个URL访问！

## 📝 必需文件

确保以下文件在GitHub仓库中：

- ✅ `streamlit_app.py` - 主应用文件
- ✅ `requirements.txt` - Python依赖
- ✅ `.streamlit/config.toml` - 配置文件（可选）

## 🔄 更新应用

每次推送代码到GitHub，Streamlit Cloud会自动重新部署：

```bash
git add .
git commit -m "更新"
git push
```

## 📚 详细说明

查看 `Streamlit_Cloud_部署指南.md` 获取完整文档。

