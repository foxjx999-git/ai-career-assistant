# AI 学习就业助手

这是一个基于 FastAPI + SQLite + React + OpenAI API 的 AI 学习就业助手项目。

用户可以输入自己的学习情况，系统会调用 AI 分析当前学习进度、已掌握技能、技能缺口，并推荐下一步学习任务。每次评估结果会保存到 SQLite 数据库中，前端可以查看历史记录、删除记录，并基于最近学习记录生成阶段总结。

## 功能

- 输入学习情况，生成 AI 学习评估
- 分析当前进度、已掌握技能、技能缺口
- 推荐下一步学习任务
- 保存学习记录到 SQLite
- 查询最近 10 条历史学习记录
- 删除学习记录
- 基于历史记录生成阶段学习总结
- 后端日志记录
- 前后端分离

## 技术栈

### 后端

- Python
- FastAPI
- SQLite
- OpenAI API
- Uvicorn

### 前端

- React
- Vite
- JavaScript
- CSS

## 项目结构

```txt
ai-career-assistant
├── backend
│   └── app
│       ├── core
│       ├── db
│       ├── routers
│       ├── schemas
│       ├── services
│       └── main.py
├── frontend
│   └── src
│       ├── api
│       ├── App.jsx
│       └── App.css
├── requirements.txt
├── README.md
└── .gitignore
```

## 后端启动

在项目根目录创建 `.env` 文件：

```env
OPENAI_API_KEY=你的 OpenAI API Key
OPENAI_MODEL=gpt-4o-mini
```

安装依赖：

```bash
pip install -r requirements.txt
```

启动后端：

```bash
uvicorn app.main:app --reload --app-dir backend
```

后端地址：

```text
http://127.0.0.1:8000
```

接口文档：

```text
http://127.0.0.1:8000/docs
```

## 前端启动

在项目根目录运行：


```bash
npm install --prefix frontend
npm run dev --prefix frontend
```

前端地址：

```text
http://localhost:5173/
```

## 主要接口

```text
GET /health
POST /api/learning/evaluate
GET /api/learning/records
DELETE /api/learning/records/{record_id}
POST /api/learning/summary
```

## 项目状态

当前版本为第一版 MVP，已完成学习评估、历史记录、删除记录、阶段总结、日志和前后端联调。

后续可以扩展：

- 用户登录
- 多用户学习记录
- 简历分析
- 岗位匹配
- RAG 学习资料问答
- 学习进度图表