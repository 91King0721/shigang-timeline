#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统计 2010-2025 年考研政治官方真题（16年×33题=528道选择题）分科目、分年份、分题号答案分布，
生成零依赖前端数据文件 choice-stats-data.js。

用法：
  python3 scripts/build_choice_stats.py <official_years_dir> <subject_docx_dir>
  或设置环境变量 SHIGANG_OFFICIAL_DIR 与 SHIGANG_SUBJECT_DIR
"""

import json
import os
import re
import subprocess
import sys
from collections import Counter
import docx

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_JS_PATH = os.path.join(PROJECT_DIR, "choice-stats-data.js")

SUBJECT_DEFS = [
    ("all", "全卷总览", "全卷", "第 1–33 题"),
    ("mayuan", "马克思主义基本原理", "马原", "单选 1–4 · 多选 17–21"),
    ("mzt", "毛中特与新思想", "毛中特·新思想", "单选 5–8 · 多选 22–26"),
    ("shigang", "中国近现代史纲要", "史纲", "单选 9–12 · 多选 27–29"),
    ("sixiu", "思想道德与法治", "思修法治", "单选 13–14 · 多选 30–31"),
    ("shizheng", "形势与政策及当代", "时政当代", "单选 15–16 · 多选 32–33"),
]
SUBJECT_NAME_MAP = {sid: sname for sid, _, sname, _ in SUBJECT_DEFS}


def read_any_doc(path):
    """Read text from .docx paragraphs/tables or .doc via macOS textutil."""
    if path.endswith(".docx"):
        doc = docx.Document(path)
        parts = [p.text for p in doc.paragraphs]
        for t in doc.tables:
            for row in t.rows:
                parts.append(" | ".join(c.text.strip() for c in row.cells))
        return "\n".join(parts)
    if path.endswith(".doc"):
        return subprocess.check_output(["textutil", "-convert", "txt", "-stdout", path], text=True)
    raise ValueError(f"Unsupported file type: {path}")


def normalize_ans(raw):
    return "".join(sorted(set(raw.upper())))


def parse_official_year(txt):
    """Parse all 33 multiple-choice official answer keys for a given year."""
    ans = {}

    # Layer 1: explicit per-question tags like "1.【答案】A" (2010-2016)
    for m in re.finditer(r"(?:^|\n)\s*(\d{1,2})\s*[\.、．]\s*【(?:参考)?答案】\s*([A-Da-d]{1,4})", txt):
        num = int(m.group(1))
        val = normalize_ans(m.group(2))
        if (1 <= num <= 16 and len(val) == 1) or (17 <= num <= 33 and 2 <= len(val) <= 4):
            ans[num] = val
    if len(ans) == 33:
        return ans

    # Layer 2: tail compact answer table around the final "17.XX" block (2017-2023, 2025)
    m_multi = list(re.finditer(r"17\s*[\.、．]\s*[A-Da-d]{2,4}", txt))
    if m_multi:
        pos = m_multi[-1].start()
        sub = txt[max(0, pos - 1500):pos + 2500]
        cut = re.search(r"(?:三、\s*分析题|34\s*[\.、．]\s*【)", sub)
        if cut:
            sub = sub[:cut.start()]
        for m in re.finditer(r"(?<!\d)(\d{1,2})\s*[\.、．:：]\s*([A-Da-d]{1,4})(?![A-Za-z0-9])", sub):
            num = int(m.group(1))
            val = normalize_ans(m.group(2))
            if (1 <= num <= 16 and len(val) == 1) or (17 <= num <= 33 and 2 <= len(val) <= 4):
                ans[num] = val
    if len(ans) == 33:
        return ans

    # Layer 3: inline per-question answer before analysis section (2024)
    cut = re.search(r"三、\s*分析题", txt)
    body = txt[:cut.start()] if cut else txt
    cur_num = None
    for line in body.splitlines():
        s = line.strip()
        if not s:
            continue
        qm = re.match(r"^(\d{1,2})\s*[\.、．]\s*", s)
        if qm:
            n = int(qm.group(1))
            if 1 <= n <= 33:
                cur_num = n
        am = re.search(r"(?:【(?:参考)?答案】|答案[：:]|答[：:])\s*([A-Da-d]{1,4})", s)
        if am and cur_num is not None:
            val = normalize_ans(am.group(1))
            if (1 <= cur_num <= 16 and len(val) == 1) or (17 <= cur_num <= 33 and 2 <= len(val) <= 4):
                ans[cur_num] = val
    return ans


def build_subject_map(subject_dir):
    """Map (year, num) -> subject key using by-subject docx files + verified fixes."""
    subj_map = {}
    q_re = re.compile(r"^\s*\d+\s*[\.、．]?\s*[\(（]\s*(20\d{2})\s*年?\s*第?\s*(\d+)\s*题\s*[\)）]")
    subject_files = [
        ("mayuan", "马原真题2010-2025.docx"),
        ("mzt", "毛中特真题2010-2025.docx"),
        ("shigang", "史纲真题2010-2025.docx"),
        ("sixiu", "思修真题2010-2025.docx"),
    ]
    for skey, fn in subject_files:
        fpath = os.path.join(subject_dir, fn)
        if not os.path.isfile(fpath):
            raise FileNotFoundError(f"Missing subject docx: {fpath}")
        doc = docx.Document(fpath)
        for p in doc.paragraphs:
            m = q_re.match(p.text.strip())
            if m:
                y, n = int(m.group(1)), int(m.group(2))
                if (y, n) not in subj_map:
                    subj_map[(y, n)] = skey

    # Verified fixes for two source typos in subject-split docx files:
    # (2014, 14) moral/legal question was mistyped as 2013 Q14; (2022, 23) WTO question lacked header
    subj_map[(2014, 14)] = "sixiu"
    subj_map[(2022, 23)] = "mzt"

    # Q15, Q16, Q32, Q33 are Situation & Policy / Contemporary World Economy & Politics each year
    for y in range(2010, 2026):
        for n in (15, 16, 32, 33):
            subj_map[(y, n)] = "shizheng"

    return subj_map


def compute_stats_bucket(recs):
    s = [r for r in recs if r["type"] == "single"]
    m = [r for r in recs if r["type"] == "multi"]
    sc = Counter(r["answer"] for r in s)
    ml = Counter(r["len"] for r in m)
    la = Counter(ch for r in m for ch in r["answer"])
    mc = Counter(r["answer"] for r in m)
    combos_sorted = sorted(mc.items(), key=lambda x: (-x[1], x[0]))
    return {
        "single": {
            "total": len(s),
            "counts": {k: sc[k] for k in ("A", "B", "C", "D")},
        },
        "multi": {
            "total": len(m),
            "countByLen": {str(k): ml[k] for k in (2, 3, 4)},
            "letterAppear": {k: la[k] for k in ("A", "B", "C", "D")},
            "combos": [{"combo": k, "count": v} for k, v in combos_sorted],
        },
    }


def max_consecutive_run(seq):
    if not seq:
        return 0
    best = 1
    cur = 1
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 1
    return best


def main():
    official_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("SHIGANG_OFFICIAL_DIR", "")
    subject_dir = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("SHIGANG_SUBJECT_DIR", "")
    if not official_dir or not subject_dir or not os.path.isdir(official_dir) or not os.path.isdir(subject_dir):
        print(
            "Usage: python3 scripts/build_choice_stats.py <official_years_dir> <subject_docx_dir>  "
            "(or set SHIGANG_OFFICIAL_DIR and SHIGANG_SUBJECT_DIR)",
            file=sys.stderr,
        )
        sys.exit(1)

    subj_map = build_subject_map(subject_dir)

    year_files = {}
    for fn in sorted(os.listdir(official_dir)):
        m = re.search(r"(20(?:1\d|2[0-5]))", fn)
        if m and (fn.endswith(".docx") or fn.endswith(".doc")):
            y = int(m.group(1))
            if 2010 <= y <= 2025:
                year_files[y] = os.path.join(official_dir, fn)

    assert sorted(year_files.keys()) == list(range(2010, 2026)), f"Missing years: {set(range(2010, 2026)) - set(year_files)}"

    records = []
    for y in range(2010, 2026):
        ans = parse_official_year(read_any_doc(year_files[y]))
        assert len(ans) == 33, f"Year {y} expected 33 answers, got {len(ans)}"
        for n in range(1, 34):
            assert (y, n) in subj_map, f"Unmapped subject for ({y}, {n})"
            a = ans[n]
            records.append({
                "year": y,
                "num": n,
                "type": "single" if n <= 16 else "multi",
                "subject": subj_map[(y, n)],
                "answer": a,
                "len": len(a),
            })

    assert len(records) == 528, f"Expected 528 records, got {len(records)}"
    single_all = [r for r in records if r["type"] == "single"]
    multi_all = [r for r in records if r["type"] == "multi"]
    assert len(single_all) == 256 and len(multi_all) == 272

    subj_counts = Counter(r["subject"] for r in records)
    assert sum(subj_counts.values()) == 528
    assert subj_counts["mayuan"] == 142
    assert subj_counts["mzt"] == 145
    assert subj_counts["shigang"] == 108
    assert subj_counts["sixiu"] == 69
    assert subj_counts["shizheng"] == 64

    subjects_out = []
    for sid, name, short_name, hint in SUBJECT_DEFS:
        sub_all = records if sid == "all" else [r for r in records if r["subject"] == sid]
        sub_rec5 = [r for r in sub_all if r["year"] >= 2021]
        subjects_out.append({
            "id": sid,
            "name": name,
            "shortName": short_name,
            "rangeHint": hint,
            "allTime": compute_stats_bucket(sub_all),
            "recent5": compute_stats_bucket(sub_rec5),
        })

    by_year = []
    for y in range(2010, 2026):
        yr_s = [r for r in records if r["year"] == y and r["type"] == "single"]
        yr_m = [r for r in records if r["year"] == y and r["type"] == "multi"]
        assert len(yr_s) == 16 and len(yr_m) == 17
        sc = Counter(r["answer"] for r in yr_s)
        ml = Counter(r["len"] for r in yr_m)
        yr_map = {r["num"]: r["answer"] for r in yr_s + yr_m}
        seq = [yr_map[n] for n in range(1, 17)]
        by_year.append({
            "year": y,
            "singleCounts": {k: sc[k] for k in ("A", "B", "C", "D")},
            "singleMaxRun": max_consecutive_run(seq),
            "isBalanced4444": all(sc[k] == 4 for k in ("A", "B", "C", "D")),
            "multiByLen": {str(k): ml[k] for k in (2, 3, 4)},
            "q15": yr_map[15],
            "q16": yr_map[16],
            "q32": yr_map[32],
            "q33": yr_map[33],
        })

    by_multi_num = []
    for n in range(17, 34):
        sub = [r for r in multi_all if r["num"] == n]
        sub5 = [r for r in sub if r["year"] >= 2021]
        primary_sid = Counter(r["subject"] for r in sub).most_common(1)[0][0]
        c_all = Counter(r["len"] for r in sub)
        c_5 = Counter(r["len"] for r in sub5)
        combos = sorted(Counter(r["answer"] for r in sub).items(), key=lambda x: (-x[1], x[0]))
        by_multi_num.append({
            "num": n,
            "primarySubject": SUBJECT_NAME_MAP[primary_sid],
            "primarySubjectId": primary_sid,
            "countByLen": {str(k): c_all[k] for k in (2, 3, 4)},
            "recent5ByLen": {str(k): c_5[k] for k in (2, 3, 4)},
            "topCombos": [{"combo": k, "count": v} for k, v in combos[:5]],
        })

    by_single_num = []
    for n in range(1, 17):
        sub = [r for r in single_all if r["num"] == n]
        primary_sid = Counter(r["subject"] for r in sub).most_common(1)[0][0]
        sc = Counter(r["answer"] for r in sub)
        by_single_num.append({
            "num": n,
            "primarySubject": SUBJECT_NAME_MAP[primary_sid],
            "primarySubjectId": primary_sid,
            "counts": {k: sc[k] for k in ("A", "B", "C", "D")},
        })

    payload = {
        "meta": {
            "yearStart": 2010,
            "yearEnd": 2025,
            "yearCount": 16,
            "totalQuestions": 528,
            "singleTotal": 256,
            "multiTotal": 272,
            "recentStart": 2021,
            "recentCount": 5,
        },
        "subjects": subjects_out,
        "byYear": by_year,
        "byMultiNum": by_multi_num,
        "bySingleNum": by_single_num,
    }

    js_content = (
        "// Auto-generated by scripts/build_choice_stats.py from 2010-2025 official exam keys (528 choice questions).\n"
        "// Zero external dependency; works on GitHub Pages and file:// offline.\n"
        "window.CHOICE_STATS_DATA = "
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + ";\n"
    )
    with open(OUTPUT_JS_PATH, "w", encoding="utf-8") as f:
        f.write(js_content)

    print(f"SUCCESS: Wrote 528 choice question stats to {OUTPUT_JS_PATH}")
    print("Subject totals:", dict(subj_counts))


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("ASSERTION FAILED:", e, file=sys.stderr)
        sys.exit(1)
