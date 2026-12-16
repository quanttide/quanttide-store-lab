# CHANGELOG

所有显著变更都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)。

版本遵循语义化版本规范：0.0.x（探索期）→ 0.x.y（验证期）→ x.y.z（正式期）

---

## [Unreleased]

### 变更

- `src/lite/` 重做为 SOFA COFFEE（悦达889店）门店宣传站：信息 `data/sofa-coffee.json` 与模板 `templates/store.html` 自 qtstore 移入，`build.py` 生成上线位 `src/index.html`（原梧桐巷咖啡馆经营看板下线）
- 上线位不再手写：Pages workflow 先跑 `python3 src/lite/build.py` 再发布

### Removed

- 删除 `prototypes/wutongxiang-coffee-dashboard.html`：与上线位 `src/lite/src/index.html` 同内容，保留单一正本

### 新增

- 上线：`src/lite/src/index.html`（梧桐巷咖啡馆经营看板）经 GitHub Actions 发布到 GitHub Pages，push main 自动部署

- 新增 `prototypes/wutongxiang-coffee-dashboard.html`：梧桐巷咖啡馆 · 门店经营看板原型（营业额、客流、客单价、热销商品、库存预警、7 天趋势，单文件内联无外链），团队成员制作，来源 <https://ac327c17616cb40c.app.workbuddy.host/?sharecode=OHGNKPSGWM>
