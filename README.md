# aiao.io 企业官网

上海艾奥网络科技有限公司的中英文静态企业官网，以「用 AI 创造更好的产品」为主题。

原生 HTML、CSS 与 JavaScript，使用 Vite 构建。页面无运行时框架、后端或外部字体依赖，图片、图标全部随网站发布。

## 本地开发

使用 Node.js 22.12+；Node.js 24 或更新版本亦可。

```sh
npm ci
npm run dev
```

默认访问 `http://localhost:5173`。

```sh
npm run build
npm run preview
```

构建输出为 `dist/`，可直接放到静态托管服务。

## 部署到 Cloudflare Workers

已提供 `wrangler.jsonc`，使用 Workers Static Assets 托管整个静态网站，目标域名为 `aiao.io`。部署账号需要有该域名对应 Cloudflare zone 的访问权限。

### 打标签自动发布

在 main 分支的提交上推送 `v` 开头的标签，GitHub Actions 会自动构建并发布到正式站：

```sh
git switch main && git pull
git tag v1.0.1
git push origin v1.0.1
```

流程定义在 `.github/workflows/deploy.yml`。标签指向的提交不在 main 上时会停止发布。仓库的 Actions Secrets 需要配置：

- `CLOUDFLARE_API_TOKEN`：Cloudflare API Token，需要 Workers Scripts 编辑、Workers Routes 编辑和 Zone 读取权限，域名范围限定为 `aiao.io`。
- `CLOUDFLARE_ACCOUNT_ID`：Cloudflare 账号 ID。

### 本机手动发布

首次在本机部署先登录：

```sh
npx wrangler login
```

然后发布：

```sh
npm run deploy
```

该命令会构建静态资源，明确选择正式环境，发布名为 `aiao-website` 的 Worker，并配置 `aiao.io/*` 路由，将主域名的访问交给新站。

**正式站：** `https://aiao.io`。根域名已有 DNS 记录，直接配置 Custom Domain 会报 `100117`；当前改用 Workers Route 接入，沿用根域名现有的 Cloudflare 代理 DNS 记录，无需删除记录或额外申请 DNS 编辑权限。路由只匹配 `aiao.io/*`，其他产品子域名不受影响。

已配置独立的预览环境，可以先发布到 Workers.dev：

```sh
npm run deploy:preview
```

预览 Worker 为 `aiao-website-preview`，当前账号的预览地址是 `https://aiao-website-preview.aiao.workers.dev`。预览与正式站分开部署，页面的 canonical 和 sitemap 始终指向正式域名。

也可以在 Cloudflare Workers 的 Git 集成中连接此仓库，设置构建命令 `npm run build`、部署命令 `npx wrangler deploy --env ""`。本项目根目录即构建根目录。

`public/_headers` 提供安全响应头，并允许域名现有 Cloudflare Web Analytics 自动注入的脚本，`404.html` 为真实的未找到页面。`robots.txt`、`sitemap.xml`、canonical 和社交分享图片均使用 `https://aiao.io`。

## 语言

按浏览器的首选语言自动显示：`zh`、`zh-CN`、`zh-TW` 等中文偏好显示简体中文，英文及其他语言偏好显示英文。不依赖 IP 地址、第三方翻译服务或服务端。

`public/i18n.js` 统一维护中英文文案，覆盖首页、导航、按钮、无障碍标签、页面标题、社交元数据和 404 页面。语言在页面开始解析时确定，英文文案在布局和动画初始化前替换，避免先显示中文再切换。英文单独调整了标题字号与移动端间距。

`index.html` 和 `public/404.html` 保留完整中文内容，禁用 JavaScript 时仍可直接阅读和使用产品入口。修改文案时，同步更新 HTML 中的中文回退内容与翻译表。

## 页面与产品

- 品牌首页：品牌理念、官方蓝红 Logo 视觉、产品入口；去除重复分类、网址、装饰标签和泛泛的说明，只保留产品介绍与必要信息。
- 产品生态：标题居中，去除顶部额外留白；直接展示 RxDB 主卡和三款产品卡片，RxDB 介绍最小字号为 20px。
- 开源共建：RxDB 源代码与 MIT 开源许可介绍。
- 关于艾奥：标题与三项价值主张居中；公司名称保留在页脚左侧，AI 产品开发说明放在页脚右侧。
- 首屏 Logo 周围采用同心圆轨道，蓝色、橙红色小球与装饰符号缓慢环绕；开源区域的双色光点也沿圆形轨道运行。
- 首屏使用鼠标跟随的 CSS 3D 分层视差，滚动时 Logo、开源图形和底部装饰产生小幅位移；桌面产品卡片支持悬浮倾斜。
- 使用原生 JavaScript 与 requestAnimationFrame 插值，数值稳定后停止渲染；首屏和开源图形离开视口后暂停各自的环绕动画，后台标签页也会暂停。
- 手机端采用较小幅度的滚动与悬浮效果，不接入设备姿态传感器。系统开启「减少动态效果」时自动关闭动画与视差，运行中更改偏好也会立即生效。
- 导航栏的 aiao 文字始终显示；首屏品牌区域可见时隐藏旁边的 Logo 图片，滚过品牌区域后图片淡入并轻微下移，回到首屏时淡出。图片隐藏时文字左对齐，图片出现时文字平滑右移，导航位置保持固定；开启「减少动态效果」时直接切换。
- 大屏幕使用流式内容宽度：1920px 视口约 1520px、2560px 视口约 1920px，最大 2080px；同步放大首屏、产品插图和字号。1800px 以上的两侧留白加入淡蓝网格、光晕和轨道线。
- 移动端导航、键盘焦点、跳转正文链接支持。

| 产品 | 定位 | 状态 | 入口 |
| --- | --- | --- | --- |
| RxDB | Local-first TypeScript 全栈数据层 | 开源项目 | https://docs.aiao.io |
| Aiao Media | 创作工作台 | 开发中 | https://media.aiao.io |
| Isleway | 桌面隐私浏览器，可为每个身份使用独立的浏览数据和代理 | 开发中 | http://isleway.aiao.io |
| Aiao Desktop | 浏览器里的 macOS 风格桌面，用 Finder 管理文件，在终端运行代码 | 开发中 | https://desktop-site.aiao.io |

[RxDB 源码](https://github.com/aiao-io/aiao)

## 内容维护

- `index.html`：公司信息、产品说明、跳转地址、SEO 元数据。
- `src/style.css`：基础样式及桌面布局。
- `src/responsive.css`：响应式布局与减少动态效果设置。
- `src/main.js`：导航 Logo 显隐、移动菜单、入场效果、上海时区版权年份。
- `src/motion.js`、`src/motion.css`：鼠标视差、滚动视差、卡片倾斜及动态效果偏好处理。
- `public/i18n.js`：浏览器语言识别、中英文文案和页面翻译。
- `public/assets/`：用户提供的原始 Logo、网页优化版品牌图标、社交分享图片。
- `wrangler.jsonc`：Cloudflare 发布名、静态资源目录、自定义域名。

页面正文直接写在 HTML 中，关闭 JavaScript 仍可阅读内容并打开已提供的产品入口。Isleway 卡片使用应用图标并链接到产品官网，Aiao Desktop 卡片使用产品截图与官方图标，文案依据 [Aiao Desktop README](https://github.com/aiao-io/rxdb/blob/012-web-desktop-product/aiao-desktop/README.md)。

`public/assets/logo.png` 是平面品牌 Logo，`public/assets/logo-2.png` 是立体品牌 Logo。导航和页脚使用平面版的优化资源，首屏使用立体版。整站采用白底、深蓝文字和亮蓝强调色，橙红色用于少量点缀。原始 Logo 文件保持不变。

`scripts/generate-assets.py` 根据这两份 Logo 生成网页优化图片、favicon、触屏图标与分享封面。生成后的资源已包含在 `public/assets` 中，正常开发及部署无需运行 Python。重新生成需要 Pillow，以及 macOS 的 Arial / 苹方或冬青字体。
