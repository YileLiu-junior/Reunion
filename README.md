# Reunion MVP

Reunion 是一个本地优先的每日回顾 Web 应用。它帮助单个用户记录当天经历、自动解析项目标签，并按日期或项目回看历史。

## 功能

- 四段式每日回顾录入
- 本地 JSONL 持久化
- 基于 `data/projects.json` 的规则项目解析
- 历史记录列表、展开阅读、日期筛选、项目筛选
- 明确的空状态、加载状态、错误状态和保存成功反馈

## 技术栈

- 前端：React + Vite + TailwindCSS + Fetch API
- 后端：FastAPI + Pydantic
- 存储：`data/diary.jsonl` 与 `data/projects.json`

## 目录

```text
backend/   FastAPI API、解析器、存储与测试
frontend/  React 应用、样式与前端测试
data/      本地数据文件
docs/      设计文档与实现计划
```

## 启动

### 1. 启动后端

```bash
cd backend
F:\Miniconda3\python.exe -m pip install -r requirements.txt
F:\Miniconda3\python.exe -m uvicorn app.main:app --reload --port 8000
```

默认读取仓库根目录下的 `data/`。如果需要改数据目录，可以设置环境变量：

```bash
set REUNION_DATA_DIR=F:\your\data\dir
```

### 推荐的 API Key 接入方式

如果你计划把这个项目上传到 GitHub，并希望别人可以按 README 直接复现，推荐使用：

- 仓库根目录下的 `.env` 文件
- 一个提交到仓库的 [.env.example](/F:/Program%20Files/Reunion/.env.example) 模板
- 一个不提交到仓库的真实 `.env`

这是比“手动去系统设置里加环境变量”更可复现的做法，因为任何人 clone 项目后都能按固定步骤完成配置，而不会依赖各自机器的系统界面操作。

#### 具体操作

1. 在仓库根目录复制一份模板文件

```bash
copy .env.example .env
```

2. 打开根目录下的 `.env`，把 `DEEPSEEK_API_KEY` 改成你自己的 key

```env
DEEPSEEK_API_KEY=your_real_deepseek_api_key
DEEPSEEK_BASE_URL=https://api.deepseek.com
```

3. 保持 `.env` 不进入 Git

仓库已经通过 [.gitignore](/F:/Program%20Files/Reunion/.gitignore) 忽略了 `.env`，所以你可以把真实 key 放在本地 `.env` 里，而不会被误提交到 GitHub。

4. 启动后端

后端会自动读取仓库根目录下的 `.env`，不需要你再手动执行 `setx` 或去 Windows 设置面板里添加变量。

#### 为什么推荐 `.env`

- 可复现：别人只需要复制模板文件并填值
- 更适合开源仓库：可以把示例配置一起提交
- 比把 key 写进源码安全
- 对本地开发和后续部署都更容易迁移

#### 安全注意事项

- 不要把真实 API key 写进 Python 源码
- 不要把真实 `.env` 上传到 GitHub
- 不要把 key 放进前端代码或浏览器请求中
- DeepSeek key 只应该在后端读取和使用

当前后端支持从根目录 `.env` 读取以下变量：

```bash
DEEPSEEK_API_KEY=...
DEEPSEEK_BASE_URL=https://api.deepseek.com
REUNION_DATA_DIR=F:\your\data\dir
```

### 2. 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端开发服务器默认运行在 `http://localhost:5173`，并代理 `/api` 到 `http://127.0.0.1:8000`。

## 数据格式

### `data/diary.jsonl`

每行一条 JSON 记录，字段包括：

- `date`
- `timestamp`
- `raw_text`
- `sections`
- `projects`
- `events`
- `summary`

### `data/projects.json`

存放项目名称、关键词和颜色，用于规则匹配项目标签。

## 验证命令

### 后端测试

```bash
cd backend
F:\Miniconda3\python.exe -m pytest
```

### 前端测试

```bash
cd frontend
npm test
```

### 前端构建

```bash
cd frontend
npm run build
```

## 当前状态

已完成：

- 后端 `POST /api/record`
- 后端 `GET /api/entries`
- 规则版 `parse_entry`
- 前端记录页与历史页
- 基础筛选与卡片展开
- 后端和前端测试
- 根目录 `.env` 配置加载
- `.env.example` 模板和 GitHub 友好的 API key 接入方式
- DeepSeek 可选集成与规则解析回退

未完成：

- 多用户、云同步、数据库等非 MVP 能力
