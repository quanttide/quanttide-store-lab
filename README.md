# quanttide-store-lab

量潮门店管理实验室——实验性与原型项目的入口。

## 目录

```
src/lite/
├── data/sofa-coffee.json     # 门店信息（唯一事实源，自 qtstore 移入）
├── templates/store.html      # 门店宣传站模板
├── build.py                  # 读 data/ 生成 src/index.html
└── src/index.html            # 上线位——单文件 HTML，GitHub Pages 发布目录
```

`src/lite/src/index.html` 是 SOFA COFFEE（悦达889店）的门店宣传站。改信息只改 `data/sofa-coffee.json`，跑 `python3 src/lite/build.py` 重新生成。

## 许可

[Apache 2.0](LICENSE)
