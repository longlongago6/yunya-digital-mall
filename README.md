# 云钥商城界面演示

这是一个公开展示的静态页面原型，用于预览商品分类、搜索、商品卡片和移动端布局。

## 本地预览

双击 `启动预览.bat`，再访问 http://127.0.0.1:8080。按 Ctrl+C 停止服务。

## 演示范围

页面商品、价格、库存和按钮均为虚构示例。不会创建订单、收款、查询真实订单或交付商品，也没有连接独角数卡、供货 API、支付宝或微信支付。

## GitHub Pages

工作流会在推送到 `main` 后发布此静态演示页面。首次发布前，需要在仓库 Settings → Pages 中把 Build and deployment 的 Source 设为 GitHub Actions。发布后，页面地址为 `https://longlongago6.github.io/yunya-digital-mall/`。

本项目仅展示静态界面。真实商城需单独部署后端、配置供货和支付服务，并妥善保护密钥及订单数据。
