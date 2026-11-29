#!/usr/bin/env python3
"""扫描文案文件中的违禁词与风险表述，返回 PASS/FAIL。"""
import sys
import re
from pathlib import Path

BANNED = [
    "治疗", "根治", "治愈", "康复", "痊愈", "包治", "无效退款",
    "治掉毛", "治皮肤病", "治拉肚子", "防癌", "抗癌",
    "身体变透明", "立刻变壮", "立刻见效",
    "最好", "第一", "国家级", "顶级", "唯一", "100%有效",
    "医生推荐", "专家认证", "网友都说",
]

SUSPICIOUS = [
    "有效", "彻底", "保证", "神器",
]


def main() -> int:
    if len(sys.argv) < 2:
        print("用法: check_copy.py <content_file>")
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"FAIL: 文件不存在 {path}")
        return 2
    text = path.read_text(encoding="utf-8")
    issues = []
    for no, line in enumerate(text.splitlines(), 1):
        for word in BANNED:
            if word in line:
                issues.append((no, word, "违禁", line.strip()))
        for word in SUSPICIOUS:
            if word in line:
                issues.append((no, word, "可疑", line.strip()))
    if not issues:
        print("PASS: 未发现违禁词或可疑表述")
        return 0
    print(f"FAIL: 发现 {len(issues)} 处风险表述")
    for no, word, level, line in issues:
        print(f"  行{no} [{level}] 命中「{word}」: {line[:60]}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
