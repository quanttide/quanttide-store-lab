#!/usr/bin/env python3
"""门店宣传站生成脚本：读 data/*.json，渲染 templates/store.html，输出 src/index.html。

用法：python3 build.py
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"
TEMPLATE = ROOT / "templates" / "store.html"
OUT = ROOT / "src" / "index.html"

REQUIRED_FIELDS = ["id", "name", "city", "category", "zone", "address"]


def main():
    files = sorted(DATA.glob("*.json"))
    if len(files) != 1:
        print(f"data/ 下应有且仅有一家门店的 json，现有 {len(files)} 个", file=sys.stderr)
        sys.exit(1)

    store = json.loads(files[0].read_text(encoding="utf-8"))

    missing = [f for f in REQUIRED_FIELDS if f not in store]
    if missing:
        print(f"{store.get('id', '<无id>')}: 缺必填字段 {'、'.join(missing)}", file=sys.stderr)
        sys.exit(1)

    page = TEMPLATE.read_text(encoding="utf-8")
    page = page.replace("{{STORE_JSON}}", json.dumps(store, ensure_ascii=False, indent=2))
    page = page.replace("{{name}}", store["name"])
    page = page.replace("{{branch}}", store.get("branch", ""))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"生成 src/index.html（{store['name']}）")


if __name__ == "__main__":
    main()
