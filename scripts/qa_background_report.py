#!/usr/bin/env python3
"""Quality checks for groundcare distributor background Markdown reports."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "## 1. 公司信息",
    "## 2. 产品与品牌结构",
    "## 3. 近期相关动态",
    "## 4. 公司公共联系方式",
    "## 5. 关键决策人信息",
    "## 6. 邮箱推测与验证结果",
    "## 7. 推荐联系对象排序",
    "## 8. 合作判断",
    "## 9. 推荐切入语",
    "## 10. 线索来源",
]

EMAIL_STATUS_TERMS = [
    "Public confirmed",
    "Valid",
    "Deliverable",
    "Accept-all",
    "Risky",
    "Unknown",
    "Invalid",
    "Undeliverable",
    "Not verified",
    "公开确认",
    "验证通过",
    "未验证",
    "无效",
]


def check(condition: bool, label: str, details: str = "") -> tuple[bool, str]:
    status = "PASS" if condition else "FAIL"
    return condition, f"{status}: {label}{' - ' + details if details else ''}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("report")
    args = parser.parse_args()

    text = Path(args.report).read_text(encoding="utf-8-sig")
    results = []

    for section in REQUIRED_SECTIONS:
        results.append(check(section in text, f"required section present: {section}"))

    urls = re.findall(r"https?://[^\s)>\]]+", text)
    emails = re.findall(r"[\w.\-+]+@[\w.\-]+\.[A-Za-z]{2,}", text)

    results.append(check(len(urls) >= 5, "at least five source/contact URLs", f"found {len(urls)}"))
    results.append(check(any("linkedin.com" in u.lower() for u in urls), "LinkedIn searched/cited"))
    results.append(check(bool(emails), "email/contact clues present", f"found {len(emails)}"))
    results.append(check(any(term in text for term in EMAIL_STATUS_TERMS), "email validation status included"))
    results.append(check("总机" in text or "电话" in text, "phone/contact path included"))
    results.append(check("是否值得联系" in text, "cooperation judgment included"))
    results.append(check("主要机会" in text and "主要障碍" in text and "下一步动作" in text, "opportunity, obstacle, next action included"))
    results.append(check("用途" in text or "来源" in text, "sources include purpose/use"))
    source_ids = re.findall(r"【S\d+】", text)
    results.append(check(len(source_ids) >= 8, "inline source IDs included", f"found {len(source_ids)}"))

    failed = False
    for ok, line in results:
        print(line)
        failed = failed or not ok
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
