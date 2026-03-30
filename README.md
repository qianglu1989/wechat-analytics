# 微信公众号数据分析系统

> 自动化抓取公众号文章数据，生成可视化分析大盘

---

## 功能特性

- 📥 自动抓取公众号文章数据（基于搜狗微信搜索）
- 📊 数据分析引擎（关键词、时间分布、来源分析）
- 📈 HTML 可视化大盘
- 📝 Markdown 分析报告
- 🔄 支持增量更新

---

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/qinglu1989/wechat-analytics.git
cd wechat-analytics
```

### 2. 抓取数据

```bash
# 安装依赖
npm install

# 抓取文章数据
node scripts/fetch_articles.js "鲁大猿" 50

# 或使用 Python（需要配置搜狗API）
python scripts/fetch_articles.py "鲁大猿"
```

### 3. 分析数据

```bash
python scripts/analyzer.py data/articles.json
```

### 4. 查看大盘

```bash
# 打开 dashboard.html
open dashboard/dashboard.html
# 或使用 Python HTTP 服务器
python -m http.server 8080
```

---

## 项目结构

```
wechat-analytics/
├── data/                    # 数据目录
│   ├── articles.json       # 原始文章数据
│   ├── analysis_report.md  # 分析报告
│   └── dashboard.html      # 可视化大盘
│
├── scripts/                 # 脚本目录
│   ├── fetch_articles.js   # Node.js 抓取脚本
│   ├── fetch_articles.py   # Python 抓取脚本
│   └── analyzer.py         # 数据分析引擎
│
├── dashboard/               # 大盘静态文件
│   └── dashboard.html      # 主大盘页面
│
├── docs/                    # 文档
│   └── API.md              # API 说明
│
├── README.md               # 本文件
└── .gitignore             # Git 忽略配置
```

---

## 数据来源

| 来源 | 说明 | 限制 |
|------|------|------|
| 搜狗微信搜索 | 免费，需解析HTML | 反爬较严 |
| 微信API | 需要公众号后台 | 需要授权 |
| 手动导出 | 公众号后台导出 | 最稳定 |

---

## 使用示例

### 抓取"鲁大猿"公众号数据

```bash
node scripts/fetch_articles.js "鲁大猿" 100 -o data/ludayuan.json
```

### 分析数据并生成报告

```bash
python scripts/analyzer.py data/ludayuan.json
```

### 查看分析报告

```bash
cat data/analysis_report.md
```

### 打开可视化大盘

```bash
# 方式1: 直接打开
open data/dashboard.html

# 方式2: HTTP 服务
cd data && python -m http.server 8080
# 访问 http://localhost:8080
```

---

## 配置说明

### 环境变量

```bash
# 可选：搜狗 Cookie（提高抓取成功率）
export SOGOU_COOKIE="your-cookie-here"

# 可选：代理设置
export HTTP_PROXY="http://127.0.0.1:7890"
```

### 微信公众号后台导出

如果自动抓取失败，可以手动导出：

1. 登录公众号后台：https://mp.weixin.qq.com/
2. 数据统计 → 文章分析
3. 选择时间范围 → 导出

将导出的 Excel/CSV 放到 `data/` 目录，然后运行分析。

---

## 常见问题

### Q: 抓取失败怎么办？
A: 
1. 检查网络连接
2. 尝试使用代理
3. 手动从公众号后台导出数据

### Q: 分析结果不准怎么办？
A: 
1. 确保数据量足够（建议100篇以上）
2. 检查数据文件格式是否正确
3. 可以手动补充关键数据

### Q: 如何定期更新数据？
A: 
```bash
# 添加定时任务
crontab -e
# 每天凌晨2点抓取
0 2 * * * cd /path/to/wechat-analytics && node scripts/fetch_articles.js "鲁大猿" 50 >> cron.log 2>&1
```

---

## 技术栈

| 技术 | 用途 |
|------|------|
| Node.js | 数据抓取脚本 |
| Python | 数据分析引擎 |
| HTML/CSS/JS | 可视化大盘 |
| GitHub Pages | 部署大盘 |

---

## 部署到 GitHub Pages

```bash
# 1. 创建 gh-pages 分支
git checkout -b gh-pages

# 2. 移动大盘文件到根目录
cp data/dashboard.html .

# 3. 提交并推送
git add .
git commit -m "Add dashboard"
git push origin gh-pages

# 4. 访问 https://qinglu1989.github.io/wechat-analytics/
```

---

## License

MIT License

---

## Contributing

欢迎提交 PR 和 Issue！
