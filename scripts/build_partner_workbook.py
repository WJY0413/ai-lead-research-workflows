#!/usr/bin/env python3
"""Build a formatted Chinese partner-background workbook from curated JSON.

Input JSON shape:
[
  {
    "编号": 1,
    "地区": "England",
    "公司名称": "Example Ltd",
    "公司网址": "https://example.com",
    "公司类型": "专业 groundcare 经销商",
    "业务简介": "...",
    "评级": "A-",
    "开发思路": "..."
  }
]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


HEADERS = ["编号", "地区", "公司名称", "公司网址", "公司类型", "业务简介", "评级", "开发思路"]


def load_rows(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, list):
        raise ValueError("Input JSON must be a list of row objects.")
    rows = []
    for idx, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Row {idx} is not an object.")
        row = {header: item.get(header, "") for header in HEADERS}
        if not row["编号"]:
            row["编号"] = idx
        rows.append(row)
    return rows


def build_workbook(rows: list[dict], output_path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "潜在合作伙伴清单"

    ws.append(HEADERS)
    for row in rows:
        ws.append([row.get(header, "") for header in HEADERS])

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:H{ws.max_row}"
    ws.sheet_view.showGridLines = False

    header_fill = PatternFill("solid", fgColor="1F4E78")
    header_font = Font(name="Microsoft YaHei", color="FFFFFF", bold=True, size=11)
    body_font = Font(name="Microsoft YaHei", size=10)
    thin = Side(style="thin", color="D9E2F3")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    rating_fills = {
        "A": PatternFill("solid", fgColor="C6EFCE"),
        "A-": PatternFill("solid", fgColor="D9EAD3"),
        "B+": PatternFill("solid", fgColor="FFF2CC"),
        "B": PatternFill("solid", fgColor="FCE4D6"),
        "B-": PatternFill("solid", fgColor="F4CCCC"),
        "C": PatternFill("solid", fgColor="E7E6E6"),
    }

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border

    for row_cells in ws.iter_rows(min_row=2):
        rating = row_cells[6].value
        for cell in row_cells:
            cell.font = body_font
            cell.border = border
            cell.alignment = Alignment(vertical="top", wrap_text=True)
        row_cells[0].alignment = Alignment(horizontal="center", vertical="top")
        row_cells[6].alignment = Alignment(horizontal="center", vertical="center")
        if rating in rating_fills:
            row_cells[6].fill = rating_fills[rating]
            row_cells[6].font = Font(name="Microsoft YaHei", bold=True, size=10)

    widths = {
        "A": 7,
        "B": 16,
        "C": 32,
        "D": 34,
        "E": 28,
        "F": 58,
        "G": 9,
        "H": 72,
    }
    for col, width in widths.items():
        ws.column_dimensions[col].width = width
    for row_idx in range(2, ws.max_row + 1):
        ws.row_dimensions[row_idx].height = 66
    ws.row_dimensions[1].height = 26

    summary = wb.create_sheet("评级说明")
    summary_rows = [
        ["评级", "含义", "建议动作"],
        ["A", "渠道能力、客户场景、服务体系和产品相关性都强。", "优先开发，建议直接约线上会议或安排样机/演示。"],
        ["A-", "高度匹配，但可能存在品牌冲突、区域限制或需进一步确认负责人。", "作为首轮重点跟进，先验证合作意愿和决策链。"],
        ["B+", "有相关客户或区域价值，但规模、草坪业务占比或服务能力需验证。", "二线开发，先轻量触达并筛选真实需求。"],
        ["B", "行业相关，但不是典型经销商或分销价值有限。", "用于资源链接、行业背书、渠道推荐或低频跟进。"],
        ["B-/C", "渠道价值弱、偏零售/平台/非机械分销。", "低优先级，仅在需要区域覆盖或曝光时使用。"],
    ]
    for item in summary_rows:
        summary.append(item)
    summary.freeze_panes = "A2"
    summary.auto_filter.ref = "A1:C6"
    summary.sheet_view.showGridLines = False
    for cell in summary[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border
    for row_cells in summary.iter_rows(min_row=2):
        for cell in row_cells:
            cell.font = body_font
            cell.border = border
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    summary.column_dimensions["A"].width = 12
    summary.column_dimensions["B"].width = 58
    summary.column_dimensions["C"].width = 62

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_json", type=Path)
    parser.add_argument("output_xlsx", type=Path)
    args = parser.parse_args()
    rows = load_rows(args.input_json)
    build_workbook(rows, args.output_xlsx)
    print(args.output_xlsx.resolve())


if __name__ == "__main__":
    main()
