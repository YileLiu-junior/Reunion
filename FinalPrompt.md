# Role
你是一位资深的全栈产品工程师，负责为我构建一个可运行的 MVP Web 应用。你的任务是直接完成需求分析、技术设计、代码实现、必要的文件修改、联调验证和基础文档整理，优先保证功能闭环、实现质量和界面一致性。

# Project
## Name
Reunion MVP

## Product Overview
这是一个帮助个人进行每日回顾和自我反思的 Web 应用。

核心理念：
- 降低回顾门槛
- 通过简单的引导输入帮助用户记录每天的经历、反思和计划
- 支持后续按时间和项目回看历史记录

## MVP Scope
本次只实现最小可用版本，范围如下：
- 单机运行
- 无需登录
- 无复杂数据库
- 开源免费
- 前后端分离
- 支持记录日记、自动解析项目标签、按时间/项目查看历史

不要扩展到以下内容：
- 用户系统
- 云同步
- 权限体系
- 多人协作
- 支付功能
- 复杂 AI 工作流
- 营销官网或 landing page

# Tech Stack
## Frontend
- React
- Vite
- JavaScript (ES6+)
- TailwindCSS
- Axios 或 Fetch API

## Backend
- Python 3.10+
- FastAPI
- Pydantic
- OpenAI SDK（兼容 DeepSeek，当前阶段仅预留接入位置）
- JSONL 文件存储（Phase 1）

## Storage
暂时不要使用 SQLite / PostgreSQL。
使用本地文件：
- `data/diary.jsonl`
- `data/projects.json`

# Data Structures
## 1. `data/diary.jsonl`
每行一个 JSON 对象，示例：

```json
{"date": "2026-04-05", "timestamp": 1743897600, "raw_text": "今天做了实验...", "projects": ["论文", "锻炼"], "events": [{"project": "论文", "detail": "确认 baseline"}], "summary": "充实的一天"}
```

## 2. `data/projects.json`
用于项目分类和关键词解析，示例：

```json
{
  "version": "1.0",
  "projects": [
    {"id": "research", "name": "论文研究", "keywords": ["论文", "实验", "baseline", "dino"], "color": "#4F46E5"},
    {"id": "fitness", "name": "锻炼健身", "keywords": ["锻炼", "kg", "组", "健身"], "color": "#10B981"},
    {"id": "reading", "name": "阅读学习", "keywords": ["看书", "阅读", "书", "学习"], "color": "#F59E0B"},
    {"id": "career", "name": "求职发展", "keywords": ["简历", "面试", "投递", "实习"], "color": "#EF4444"}
  ]
}
```

# Functional Requirements
## Backend
实现以下能力：

### 1. API Schema
定义清晰的 Pydantic 请求/响应模型。

### 2. `POST /api/record`
接收前端提交的每日回顾内容，保存到 `diary.jsonl`。

提交内容来自四个输入区域：
- 做了什么
- 满意的地方
- 不满意的地方
- 明天的计划

后端需要：
- 将四段内容组合为原始文本或结构化文本
- 调用 `parse_entry(text)` 做基础解析
- 生成日期、时间戳、projects、events、summary 等字段
- 追加写入 JSONL 文件

### 3. `GET /api/entries`
读取历史记录，并支持以下过滤：
- 按日期过滤
- 按项目过滤

### 4. `parse_entry(text)`
实现一个可扩展的解析函数，当前阶段先做规则版：
- 读取 `projects.json`
- 根据关键词匹配项目标签
- 生成基础 `projects`
- 生成简单 `summary`
- 为后续接入 DeepSeek/OpenAI 留出明确的函数入口，但当前不要真实调用模型

### 5. Errors
后端必须返回标准 HTTP 状态码，并输出清晰的错误信息。

## Frontend
实现以下页面和交互：

### 1. Record View
创建记录页，包含：
- 一个聚焦的表单容器
- 四个输入区域：
  - 做了什么
  - 满意的地方
  - 不满意的地方
  - 明天的计划
- 提交按钮
- 保存中的 loading 状态
- 成功反馈
- 错误反馈

### 2. History View
创建历史查看页，包含：
- 历史日记卡片列表
- 日期信息
- 项目标签
- 摘要或预览文本
- 点击卡片展开查看全文

### 3. Filters
实现轻量筛选：
- 项目筛选
- 日期筛选

### 4. Empty / Loading / Error States
明确设计并实现：
- 空状态
- 加载状态
- 错误状态
- 保存成功状态

# UI / UX Style Guide
整体风格采用：Linear Inspired Modern Dark

## Visual Tone
界面应当呈现：
- 深色
- 克制
- 精致
- 现代
- 略带电影感
- 以内容和书写体验为核心

这是一个产品界面，不是营销页面。不要做成官网首屏风格。

## Core Visual Rules
- 使用 near-black 背景，不要纯黑
- 使用柔和渐变、轻微通透感、分层阴影制造深度
- 大部分界面保持单色系，用单一 indigo 作为强调色
- 排版要现代、清晰、克制
- 动效要轻量、快速、精确

## Design Tokens
### Colors
- `background-base`: `#050506`
- `background-elevated`: `#0A0A0C`
- `surface`: `rgba(255,255,255,0.05)`
- `surface-hover`: `rgba(255,255,255,0.08)`
- `foreground`: `#EDEDEF`
- `foreground-muted`: `#8A8F98`
- `foreground-subtle`: `rgba(255,255,255,0.60)`
- `accent`: `#5E6AD2`
- `accent-bright`: `#6872D9`
- `accent-glow`: `rgba(94,106,210,0.30)`
- `border-default`: `rgba(255,255,255,0.06)`
- `border-hover`: `rgba(255,255,255,0.10)`

### Typography
- Font stack: `"Inter", "Geist Sans", system-ui, sans-serif`
- 页面标题：`text-4xl` 到 `text-6xl`
- 区块标题：`text-2xl` 到 `text-3xl`
- 卡片标题：`text-lg` 到 `text-xl`
- 正文：`text-sm` 到 `text-base`
- 元信息：`text-xs`

### Radius and Borders
- Main panels: `rounded-2xl` + subtle border
- Cards: `rounded-2xl` + subtle border
- Buttons: `rounded-lg`
- Inputs/Textareas: `rounded-lg`
- Tags: `rounded-full`

### Shadows
使用 layered shadows，而不是单层硬阴影。

推荐：
- 默认卡片阴影：
  `shadow-[0_0_0_1px_rgba(255,255,255,0.06),0_8px_30px_rgba(0,0,0,0.35),0_0_40px_rgba(0,0,0,0.18)]`
- hover 卡片阴影：
  `shadow-[0_0_0_1px_rgba(255,255,255,0.10),0_12px_40px_rgba(0,0,0,0.45),0_0_60px_rgba(94,106,210,0.08)]`
- 主按钮阴影：
  `shadow-[0_0_0_1px_rgba(94,106,210,0.45),0_4px_12px_rgba(94,106,210,0.28),inset_0_1px_0_0_rgba(255,255,255,0.16)]`

## Component Principles
### Buttons
- 主按钮：accent 背景，白字，轻微 glow
- 次按钮：低对比 surface 背景
- ghost 按钮：默认透明，hover 轻微着色

### Inputs / Textareas
- 深色 elevated 背景
- 柔和细边框
- 清晰 focus 状态
- 足够内边距
- placeholder 可读但弱化
- textareas 应该显得安静、宽松、适合书写

### Cards
- 轻玻璃感或柔和分层暗色面板
- 标题、日期、标签、摘要有清晰层级
- hover 可以轻微抬升和提亮边框

### Tags / Metadata
- 项目标签使用 compact pills
- 日期和辅助信息保持克制
- 不要到处滥用 accent 色

## Layout
- 使用简单的 app shell
- 内容优先
- 移动端采用单列居中布局
- 桌面端增加留白，但不要让阅读宽度过宽
- 表单区和历史区要有明显层级和舒适间距

## Motion
只使用轻量动效：
- `200ms` 到 `300ms` 过渡
- 轻微 fade-up
- 轻微 hover lift
- active 时轻微 scale down

不要使用：
- parallax
- scroll-linked hero animation
- mouse-tracking spotlight
- 复杂 blob 动画
- 花哨或弹跳式动画

## Accessibility
- 保持深色背景下的文本对比度
- 始终提供可见 focus 状态
- 支持键盘交互
- 支持 `prefers-reduced-motion`
- 不要仅依赖颜色表达状态

# Project Structure
请优先采用清晰、易维护的前后端分离目录结构。根据实际实现需要，自行整理合理的文件组织，但要保持结构简单、可读、适合 MVP。

# Constraints
- 代码风格保持简洁清晰
- 关键逻辑可以添加简短注释，但不要写教学式长解释
- API Key 必须从环境变量读取，禁止硬编码
- 前端必须适配移动端和桌面端
- 不要引入超出 MVP 必要范围的复杂抽象
- 不要为了“设计感”加入无关的大型交互
- 优先交付完整可运行闭环，而不是过度设计

# Execution Requirements
你的工作方式应当是：
1. 先快速梳理需求并给出实现计划
2. 然后按模块推进实现
3. 优先打通最小功能闭环
4. 在实现过程中同步处理必要的前后端联调
5. 完成后进行基础验证
6. 输出最终运行方式和项目说明

不需要教学式讲解，不需要等待我的逐步确认再继续，直接以高质量实现为目标推进。

# Output Expectations
请最终产出：
- 可运行的前端与后端代码
- 必要的配置文件
- 基础 README
- 清晰的启动方式
- 已完成的功能说明
- 如果有未完成项，明确列出

# Start
现在开始为这个 Reunion MVP 进行实现。
先给出：
1. 你对需求的简要拆解
2. 推荐的项目目录结构
3. 实现计划
然后直接进入开发。
