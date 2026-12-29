# KnowifyLab · ACCA BT 期末复习站

32 章、219 道复习题，包含英文题目、可折叠的中文翻译、答案解析、教师课件原图、题目到课件页的关联、错题本和批注。

- 题干下方的“▸ 中文翻译”默认收起，点击展开题干与选项的中文。
- 点击“回看课件知识点”打开关联的课件页；关闭后保留原题作答状态。
- 学习记录保存在当前浏览器，不会跨设备自动同步。可在“我的批注”导出及导入 JSON 记录。Sites 与 GitHub Pages 是不同域名，迁移记录时需要先导出再导入。
- 题目与答案保留原有的待终审提示，本仓库不代表 ACCA 官方题库。

## 发布

在仓库 Settings → Pages 中将 Source 设为 **GitHub Actions**。提交到 `main` 会运行 `.github/workflows/pages.yml`，自动构建并发布静态网站。

本仓库名是 `Livia.github.io`，账号为 `anbishen-design`，因此项目站点的默认地址是 `https://anbishen-design.github.io/Livia.github.io/`，以 Pages 设置页实际显示的地址为准。

GitHub Free 的 Pages 需要公开仓库；支持私有仓库的付费套餐可保留仓库私有。普通 Pages 网站的发布内容可以被访问者下载，请自行确定适合的访问范围。

## 本地构建

需要 Python 3.12 或更新版本，无第三方依赖：

```sh
python3 scripts/build_pages.py
python3 -m http.server 8000 --directory dist
```

打开 `http://localhost:8000/`。

`site/index.html` 是可编辑的网站源文件。为完整保留 929 张课件及教材图片，图片归档在 `site/asset-parts/`；构建脚本核对分片 SHA-256 后还原成 `dist/assets/`。发布目录仅包含网站 HTML、图片与 `.nojekyll`，不包含归档分片或本聊天的任何认证信息。
