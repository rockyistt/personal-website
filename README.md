# 董鲁祺的个人网站 / Luqi Dong's personal website

介绍我是谁、做过哪些项目。中英文双语，支持深色模式。

A bilingual (Chinese and English) site about who I am and what I have worked on.

## 本地查看 / Run locally

```bash
python -m http.server 8000 --directory public
```

然后打开 / then open <http://localhost:8000>

## 文件 / Files

网站是纯静态页面，全部在 `public/`，不需要编译。
The site is static. Everything is in `public/` and there is no build step.

- `index.html`：所有页面的文字 / all page text
- `site.css`、`theme-luka.css`：样式 / styles
- `site.js`、`lang.js`、`theme.js`：地图和图表、语言切换、深色模式 / maps and charts, language, dark mode
- `*.json`：地图数据 / map data

Vercel 按 `vercel.json` 直接发布 `public/`。
Vercel serves `public/` as set in `vercel.json`.

## 来源 / Credits

- 样式基于 / Styles based on [Luka Homepage Template](https://github.com/wzsyyh/luka-homepage-template) (MIT，见 / see `public/LICENSE-luka.txt`)
- 地图底图 / Basemaps © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors
