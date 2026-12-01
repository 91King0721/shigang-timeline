#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
从高途考研政治2010-2025年真题（教研写解析版）中精确解析史纲全部108题及
密切关联史纲时间轴的毛中特/思修交叉真题（共151题），生成前端零依赖数据文件 questions-data.js。
"""

import json
import os
import re
import sys
import docx

SOURCE_DIR = os.environ.get("SHIGANG_SOURCE_DIR", "")
PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX_HTML_PATH = os.path.join(PROJECT_DIR, "index.html")
OUTPUT_JS_PATH = os.path.join(PROJECT_DIR, "questions-data.js")

CURATED_MZT = {
    (2010, 5), (2010, 7), (2010, 22), (2010, 23),
    (2011, 6), (2011, 7),
    (2012, 21), (2012, 24),
    (2013, 8), (2013, 22), (2013, 25), (2013, 26),
    (2014, 5), (2014, 6), (2014, 22), (2014, 25),
    (2015, 6), (2015, 8),
    (2016, 6),
    (2017, 5), (2017, 7),
    (2018, 22),
    (2019, 5), (2019, 8), (2019, 22),
    (2020, 6), (2020, 7), (2020, 25), (2020, 26),
    (2021, 7), (2021, 26),
    (2022, 5),
    (2024, 5), (2024, 6), (2024, 25),
    (2025, 6), (2025, 8), (2025, 22),
}

CURATED_SX = {
    (2016, 30), (2018, 14), (2020, 13), (2023, 13), (2024, 14),
}

# 显式逐题节点映射表：确保每道真题 100% 精准归属阶段、时间轴事件与重要会议
NODE_MAPPING = {
    # --- 史纲单选题 (56题) ---
    "sg-2010-09": {"stageIds": ["stage-1"], "eventIds": ["ev-1919"], "meetingIds": [], "tags": ["五四运动", "李大钊", "马克思主义传播"]},
    "sg-2010-10": {"stageIds": ["stage-6", "stage-7"], "eventIds": ["ev-1956"], "meetingIds": ["mtg-1956-8da"], "tags": ["论十大关系", "中共八大", "社会主义建设探索"]},
    "sg-2011-09": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["鸦片战争", "反侵略失败原因", "社会制度腐败"]},
    "sg-2011-10": {"stageIds": ["stage-6"], "eventIds": ["ev-1950"], "meetingIds": [], "tags": ["抗美援朝", "国家安全", "国际威望"]},
    "sg-2012-09": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["反侵略斗争", "粉碎瓜分", "根本原因"]},
    "sg-2012-10": {"stageIds": ["stage-4", "stage-5"], "eventIds": ["ev-1938", "ev-1949"], "meetingIds": [], "tags": ["新民主主义革命", "社会主义革命", "革命前途"]},
    "sg-2013-09": {"stageIds": ["stage-0"], "eventIds": ["exp-4", "exp-5"], "meetingIds": [], "tags": ["洋务运动", "戊戌维新", "体用之争"]},
    "sg-2013-10": {"stageIds": ["stage-5"], "eventIds": ["ev-1948"], "meetingIds": [], "tags": ["解放战争", "群众路线", "血肉联系"]},
    "sg-2014-09": {"stageIds": ["stage-1"], "eventIds": ["ev-1915"], "meetingIds": [], "tags": ["新文化运动", "青年杂志", "思想启蒙"]},
    "sg-2014-10": {"stageIds": ["stage-2"], "eventIds": ["ev-1924"], "meetingIds": ["mtg-1924-gmd1"], "tags": ["国民党一大", "新三民主义", "国共合作"]},
    "sg-2014-11": {"stageIds": ["stage-3"], "eventIds": ["ev-1928"], "meetingIds": [], "tags": ["井冈山", "星星之火", "农村包围城市"]},
    "sg-2014-12": {"stageIds": ["stage-4"], "eventIds": ["ev-1941", "ev-1945"], "meetingIds": ["mtg-1945-7da"], "tags": ["中共七大", "三大作风", "批评与自我批评"]},
    "sg-2015-09": {"stageIds": ["stage-0"], "eventIds": ["exp-fail"], "meetingIds": [], "tags": ["早期探索", "失败主因", "救国出路"]},
    "sg-2015-10": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": [], "tags": ["辛亥革命", "历史局限", "反帝反封建"]},
    "sg-2015-11": {"stageIds": ["stage-1"], "eventIds": ["ev-1919"], "meetingIds": [], "tags": ["五四运动", "一战影响", "觉醒年代"]},
    "sg-2015-12": {"stageIds": ["stage-3"], "eventIds": ["ev-1929"], "meetingIds": ["mtg-1929-gt"], "tags": ["古田会议", "思想建党", "政治建军"]},
    "sg-2016-09": {"stageIds": ["stage-0"], "eventIds": ["exp-1", "exp-2"], "meetingIds": [], "tags": ["甲午战争", "民族觉醒", "鸦片战争"]},
    "sg-2016-10": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["鸦片战争", "海国图志", "师夷长技"]},
    "sg-2016-11": {"stageIds": ["stage-4"], "eventIds": ["ev-1937-qm"], "meetingIds": [], "tags": ["全民族抗战", "正面战场", "忻口会战"]},
    "sg-2016-12": {"stageIds": ["stage-5"], "eventIds": ["ev-1946", "ev-1947"], "meetingIds": [], "tags": ["五四指示", "土地政策链", "耕者有其田"]},
    "sg-2017-09": {"stageIds": ["stage-0"], "eventIds": ["exp-2"], "meetingIds": [], "tags": ["马关条约", "瓜分狂潮", "势力范围"]},
    "sg-2017-10": {"stageIds": ["stage-1"], "eventIds": ["ev-1919"], "meetingIds": [], "tags": ["五四运动", "巴黎和会", "外交失败"]},
    "sg-2017-11": {"stageIds": ["stage-3", "stage-4"], "eventIds": ["ev-1935", "ev-1945"], "meetingIds": ["mtg-1935-zy", "mtg-1945-7da"], "tags": ["遵义会议", "中共七大", "毛泽东思想成熟"]},
    "sg-2017-12": {"stageIds": ["stage-5"], "eventIds": ["ev-1947"], "meetingIds": [], "tags": ["战略进攻", "跃进大别山", "解放战争"]},
    "sg-2018-09": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["基本国情", "主要矛盾", "总钥匙"]},
    "sg-2018-10": {"stageIds": ["stage-0"], "eventIds": ["exp-4"], "meetingIds": [], "tags": ["洋务运动", "主要目的", "封建统治"]},
    "sg-2018-11": {"stageIds": ["stage-3"], "eventIds": ["ev-1928"], "meetingIds": [], "tags": ["武装斗争", "农民战争", "土地革命"]},
    "sg-2018-12": {"stageIds": ["stage-4"], "eventIds": ["ev-1941"], "meetingIds": [], "tags": ["延安整风", "反对主观主义", "整顿学风"]},
    "sg-2019-09": {"stageIds": ["stage-0"], "eventIds": ["exp-5"], "meetingIds": [], "tags": ["戊戌维新", "百日维新", "资产阶级改良"]},
    "sg-2019-10": {"stageIds": ["stage-1"], "eventIds": ["ev-1921", "ev-1922"], "meetingIds": ["mtg-1921-1da"], "tags": ["建党初期", "工人运动", "安源路矿"]},
    "sg-2019-11": {"stageIds": ["stage-3"], "eventIds": ["ev-1936"], "meetingIds": ["mtg-1935-wyb"], "tags": ["西安事变", "和平解决", "抗日民族统一战线"]},
    "sg-2019-12": {"stageIds": ["stage-5"], "eventIds": ["ev-1946"], "meetingIds": [], "tags": ["重庆谈判", "和平民主", "解放战争"]},
    "sg-2020-09": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["两大任务", "反帝反封建", "总钥匙"]},
    "sg-2020-10": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": [], "tags": ["辛亥革命", "论战焦点", "推翻清王朝"]},
    "sg-2020-11": {"stageIds": ["stage-1"], "eventIds": ["ev-1921", "ev-1922"], "meetingIds": ["mtg-1921-1da", "mtg-1922-2da"], "tags": ["建党初期", "中共二大", "群众路线"]},
    "sg-2020-12": {"stageIds": ["stage-6"], "eventIds": ["ev-1956"], "meetingIds": ["mtg-1956-8da"], "tags": ["三大改造完成", "社会主义制度", "历史标志链"]},
    "sg-2021-09": {"stageIds": ["stage-0"], "eventIds": ["exp-4"], "meetingIds": [], "tags": ["洋务运动", "官督商办", "民用企业"]},
    "sg-2021-10": {"stageIds": ["stage-4"], "eventIds": ["ev-1945"], "meetingIds": [], "tags": ["抗战胜利", "中流砥柱", "全面抗战"]},
    "sg-2021-11": {"stageIds": ["stage-5"], "eventIds": ["ev-1949"], "meetingIds": ["mtg-1949-zx"], "tags": ["政协一届全体会议", "新型政党制度", "1949枢轴"]},
    "sg-2021-12": {"stageIds": ["stage-6"], "eventIds": ["ev-1953"], "meetingIds": [], "tags": ["一化三改", "资本主义工商业", "和平赎买"]},
    "sg-2022-09": {"stageIds": ["stage-0"], "eventIds": ["exp-5"], "meetingIds": [], "tags": ["戊戌维新", "君主立宪", "中体西用"]},
    "sg-2022-10": {"stageIds": ["stage-3"], "eventIds": ["ev-1927-nc"], "meetingIds": [], "tags": ["南昌起义", "武装斗争开端", "土地革命"]},
    "sg-2022-11": {"stageIds": ["stage-5"], "eventIds": ["ev-1949"], "meetingIds": ["mtg-1949-72"], "tags": ["七届二中全会", "重心转移", "进京赶考"]},
    "sg-2022-12": {"stageIds": ["stage-6", "stage-7"], "eventIds": ["ev-1956"], "meetingIds": ["mtg-1956-8da"], "tags": ["第二次结合", "建设探索", "1956"]},
    "sg-2023-09": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["近代前夜", "落后原因", "封建制度"]},
    "sg-2023-10": {"stageIds": ["stage-3"], "eventIds": ["ev-1927-nc"], "meetingIds": ["mtg-1927-87"], "tags": ["八七会议", "土地革命", "武装起义"]},
    "sg-2023-11": {"stageIds": ["stage-4"], "eventIds": ["ev-1941", "ev-1945"], "meetingIds": [], "tags": ["延安精神", "党的宗旨", "全心全意为人民服务"]},
    "sg-2023-12": {"stageIds": ["stage-6"], "eventIds": ["ev-1953", "ev-1956"], "meetingIds": [], "tags": ["社会主义改造", "公有制", "进入社会主义"]},
    "sg-2024-10": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["鸦片战争", "半封建", "商品经济"]},
    "sg-2024-11": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": [], "tags": ["孙中山", "兴中会", "振兴中华"]},
    "sg-2024-12": {"stageIds": ["stage-3", "stage-4"], "eventIds": ["ev-1937-qq", "ev-1937-qm"], "meetingIds": [], "tags": ["七七事变", "全民族抗战", "抗战起点辨析"]},
    "sg-2024-13": {"stageIds": ["stage-5"], "eventIds": ["ev-1948"], "meetingIds": [], "tags": ["解放战争", "1948", "请示报告制度"]},
    "sg-2025-10": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["鸦片战争", "半殖民地半封建", "经济二重影响"]},
    "sg-2025-11": {"stageIds": ["stage-0"], "eventIds": ["exp-fail"], "meetingIds": [], "tags": ["实业救国", "失败主因", "民族工业"]},
    "sg-2025-12": {"stageIds": ["stage-4"], "eventIds": ["ev-1945"], "meetingIds": ["mtg-1945-7da"], "tags": ["中共七大", "毛泽东思想", "指导思想"]},
    "sg-2025-13": {"stageIds": ["stage-8"], "eventIds": ["ev-1981"], "meetingIds": ["mtg-1981-116"], "tags": ["十一届六中全会", "历史决议", "现代化重点"]},

    # --- 史纲多选题 (52题) ---
    "sg-2010-26": {"stageIds": ["stage-0"], "eventIds": ["exp-4"], "meetingIds": [], "tags": ["洋务运动", "失败原因", "封建性"]},
    "sg-2010-27": {"stageIds": ["stage-3"], "eventIds": ["ev-1928"], "meetingIds": [], "tags": ["农村包围城市", "革命新道路", "国情依据"]},
    "sg-2010-28": {"stageIds": ["stage-4"], "eventIds": ["ev-1941"], "meetingIds": [], "tags": ["皖南事变", "抗日民族统一战线", "有理有利有节"]},
    "sg-2010-29": {"stageIds": ["stage-5"], "eventIds": ["ev-1946"], "meetingIds": [], "tags": ["解放战争", "第二条战线", "学生运动"]},
    "sg-2011-26": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": [], "tags": ["辛亥革命", "完全意义", "资产阶级民主革命"]},
    "sg-2011-27": {"stageIds": ["stage-4"], "eventIds": ["ev-1945"], "meetingIds": [], "tags": ["抗战胜利", "开罗宣言", "波茨坦公告"]},
    "sg-2011-28": {"stageIds": ["stage-4"], "eventIds": ["ev-1941"], "meetingIds": [], "tags": ["延安整风", "主观主义", "教条与经验主义"]},
    "sg-2011-29": {"stageIds": ["stage-6"], "eventIds": ["ev-1953", "ev-1956"], "meetingIds": [], "tags": ["农业合作化", "三大改造", "土地政策链"]},
    "sg-2012-26": {"stageIds": ["stage-0"], "eventIds": ["exp-2"], "meetingIds": [], "tags": ["条约链", "望厦条约", "黄埔条约"]},
    "sg-2012-27": {"stageIds": ["stage-0"], "eventIds": ["exp-4"], "meetingIds": [], "tags": ["洋务运动", "新式学堂", "近代教育"]},
    "sg-2012-28": {"stageIds": ["stage-4"], "eventIds": ["ev-1937-qm", "ev-1938"], "meetingIds": [], "tags": ["全面抗战", "游击战争", "战略地位"]},
    "sg-2012-29": {"stageIds": ["stage-7"], "eventIds": ["ev-1958"], "meetingIds": [], "tags": ["人民内部矛盾", "社会主义建设探索", "1957"]},
    "sg-2013-27": {"stageIds": ["stage-2"], "eventIds": ["ev-1924", "ev-1926"], "meetingIds": [], "tags": ["大革命", "国共合作", "比较辛亥革命"]},
    "sg-2013-28": {"stageIds": ["stage-3"], "eventIds": ["ev-1934"], "meetingIds": [], "tags": ["长征开始", "左倾错误", "王明路线"]},
    "sg-2013-29": {"stageIds": ["stage-4"], "eventIds": ["ev-1945"], "meetingIds": [], "tags": ["抗战胜利原因", "中流砥柱", "全民族抗战"]},
    "sg-2013-30": {"stageIds": ["stage-6"], "eventIds": ["ev-1956"], "meetingIds": [], "tags": ["三大改造完成", "社会主义基本制度", "社会变革"]},
    "sg-2014-27": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": [], "tags": ["辛亥革命", "临时约法", "民主共和"]},
    "sg-2014-28": {"stageIds": ["stage-0"], "eventIds": ["exp-2"], "meetingIds": [], "tags": ["马关条约", "钓鱼岛", "国际文件"]},
    "sg-2014-29": {"stageIds": ["stage-5"], "eventIds": ["ev-1946"], "meetingIds": [], "tags": ["重庆谈判", "和平民主", "解放战争"]},
    "sg-2015-27": {"stageIds": ["stage-0"], "eventIds": ["exp-2"], "meetingIds": [], "tags": ["甲午战争", "马关条约", "条约链"]},
    "sg-2015-28": {"stageIds": ["stage-5"], "eventIds": ["ev-1946"], "meetingIds": [], "tags": ["重庆政协", "和平建国", "解放战争"]},
    "sg-2015-29": {"stageIds": ["stage-8"], "eventIds": ["ev-1981"], "meetingIds": ["mtg-1981-116"], "tags": ["毛泽东思想评价", "十一届六中全会", "科学内涵"]},
    "sg-2016-27": {"stageIds": ["stage-0"], "eventIds": ["exp-5"], "meetingIds": [], "tags": ["戊戌维新", "百日维新", "失败原因"]},
    "sg-2016-28": {"stageIds": ["stage-1"], "eventIds": ["ev-1915"], "meetingIds": [], "tags": ["新文化运动", "民主与科学", "思想解放"]},
    "sg-2016-29": {"stageIds": ["stage-8"], "eventIds": ["ev-1992"], "meetingIds": ["mtg-1992-14da"], "tags": ["南方谈话", "中共十四大", "社会主义本质"]},
    "sg-2017-27": {"stageIds": ["stage-0"], "eventIds": ["exp-1", "exp-2"], "meetingIds": [], "tags": ["经济掠夺", "殖民控制", "鸦片战争"]},
    "sg-2017-28": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": ["mtg-1924-gmd1"], "tags": ["孙中山", "辛亥革命", "国民党一大"]},
    "sg-2017-29": {"stageIds": ["stage-8"], "eventIds": ["ev-1978"], "meetingIds": ["mtg-1978-113"], "tags": ["十一届三中全会", "伟大转折", "改革开放"]},
    "sg-2018-27": {"stageIds": ["stage-3"], "eventIds": ["ev-1929"], "meetingIds": ["mtg-1929-gt"], "tags": ["古田会议", "思想建党", "政治建军"]},
    "sg-2018-28": {"stageIds": ["stage-4"], "eventIds": ["ev-1937-qm", "ev-1938"], "meetingIds": ["mtg-1937-lc"], "tags": ["抗日根据地", "三三制", "减租减息"]},
    "sg-2018-29": {"stageIds": ["stage-6"], "eventIds": ["ev-1953"], "meetingIds": [], "tags": ["一化三改", "过渡时期总路线", "社会主义改造"]},
    "sg-2019-27": {"stageIds": ["stage-3"], "eventIds": ["ev-1928"], "meetingIds": [], "tags": ["井冈山", "农村革命根据地", "工农武装割据"]},
    "sg-2019-28": {"stageIds": ["stage-5"], "eventIds": ["ev-1949"], "meetingIds": [], "tags": ["1949枢轴", "新中国成立", "新民主主义胜利"]},
    "sg-2019-29": {"stageIds": ["stage-8"], "eventIds": ["ev-1978"], "meetingIds": ["mtg-1978-113"], "tags": ["十一届三中全会", "农村改革", "改革开放"]},
    "sg-2020-27": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["反侵略斗争", "粉碎瓜分", "不平等条约"]},
    "sg-2020-28": {"stageIds": ["stage-1"], "eventIds": ["ev-1919"], "meetingIds": [], "tags": ["五四运动", "早期马克思主义", "李大钊"]},
    "sg-2020-29": {"stageIds": ["stage-6"], "eventIds": ["ev-1950"], "meetingIds": [], "tags": ["抗美援朝", "国际威望", "和平环境"]},
    "sg-2021-27": {"stageIds": ["stage-0"], "eventIds": ["exp-1"], "meetingIds": [], "tags": ["鸦片战争", "近代史起点", "社会性质变化"]},
    "sg-2021-28": {"stageIds": ["stage-1"], "eventIds": ["ev-1919"], "meetingIds": [], "tags": ["五四运动", "马克思主义传播", "早期信仰者"]},
    "sg-2021-29": {"stageIds": ["stage-7"], "eventIds": ["ev-1961", "ev-1971", "ev-1976"], "meetingIds": [], "tags": ["建设探索时期", "工业体系", "两弹一星"]},
    "sg-2022-27": {"stageIds": ["stage-3"], "eventIds": ["ev-1935"], "meetingIds": ["mtg-1935-zy"], "tags": ["遵义会议", "生死攸关转折", "独立自主"]},
    "sg-2022-28": {"stageIds": ["stage-8"], "eventIds": ["ev-1981"], "meetingIds": ["mtg-1981-116"], "tags": ["十一届六中全会", "毛泽东思想活的灵魂", "历史决议"]},
    "sg-2022-29": {"stageIds": ["stage-8", "stage-9"], "eventIds": ["ev-1978", "ev-2013", "ev-2021"], "meetingIds": ["mtg-1978-113", "mtg-2013-183", "mtg-2021-196"], "tags": ["十八届三中全会", "十九届六中全会", "全面深化改革"]},
    "sg-2023-27": {"stageIds": ["stage-0"], "eventIds": ["exp-6"], "meetingIds": [], "tags": ["辛亥革命", "民报新民丛报", "革命与改良论战"]},
    "sg-2023-28": {"stageIds": ["stage-3"], "eventIds": ["ev-1928"], "meetingIds": [], "tags": ["反对本本主义", "土地革命", "调查研究"]},
    "sg-2023-29": {"stageIds": ["stage-8"], "eventIds": ["ev-1978"], "meetingIds": ["mtg-1978-113"], "tags": ["十一届三中全会", "伟大觉醒", "改革开放"]},
    "sg-2024-27": {"stageIds": ["stage-2"], "eventIds": ["ev-1924", "ev-1926"], "meetingIds": [], "tags": ["大革命", "国共合作", "北伐战争"]},
    "sg-2024-28": {"stageIds": ["stage-6", "stage-7"], "eventIds": ["ev-1956"], "meetingIds": ["mtg-1956-8da"], "tags": ["第二次结合", "1956方针", "人民内部矛盾"]},
    "sg-2024-29": {"stageIds": ["stage-4", "stage-9"], "eventIds": ["ev-1938", "ev-2022"], "meetingIds": ["mtg-2022-20da"], "tags": ["中共二十大", "自我革命", "伟大工程"]},
    "sg-2025-27": {"stageIds": ["stage-1"], "eventIds": ["ev-1921"], "meetingIds": ["mtg-1921-1da"], "tags": ["中共一大", "历史特点", "新型政党"]},
    "sg-2025-28": {"stageIds": ["stage-4"], "eventIds": ["ev-1938"], "meetingIds": ["mtg-1938-66"], "tags": ["六届六中全会", "马克思主义中国化", "纠正右倾"]},
    "sg-2025-29": {"stageIds": ["stage-8"], "eventIds": ["ev-1992"], "meetingIds": ["mtg-1992-14da", "mtg-1982-12da"], "tags": ["南方谈话", "中共十四大", "中共十二大"]},

    # --- 毛中特交叉精选 (38题，精准补充建国后、改革开放与新时代节点) ---
    "mzt-2010-05": {"stageIds": ["stage-8"], "eventIds": ["ev-1981"], "meetingIds": ["mtg-1981-116"], "tags": ["十一届六中全会", "主要矛盾", "初级阶段"]},
    "mzt-2010-07": {"stageIds": ["stage-8"], "eventIds": ["ev-2007"], "meetingIds": ["mtg-2007-17da"], "tags": ["中共十七大", "生态文明", "资源节约"]},
    "mzt-2010-22": {"stageIds": ["stage-6"], "eventIds": ["ev-1953"], "meetingIds": [], "tags": ["过渡时期总路线", "一化三改", "建设与改造并举"]},
    "mzt-2010-23": {"stageIds": ["stage-6"], "eventIds": ["ev-1954"], "meetingIds": ["mtg-1954-npc1"], "tags": ["第一届全国人大", "根本政治制度", "人民代表大会"]},
    "mzt-2011-06": {"stageIds": ["stage-8"], "eventIds": ["ev-1997"], "meetingIds": ["mtg-1997-15da"], "tags": ["中共十五大", "基本经济制度", "非公有制经济"]},
    "mzt-2011-07": {"stageIds": ["stage-8"], "eventIds": ["ev-2007"], "meetingIds": ["mtg-2007-17da"], "tags": ["中共十七大", "基本路线", "社会和谐"]},
    "mzt-2012-21": {"stageIds": ["stage-6"], "eventIds": ["ev-1953"], "meetingIds": [], "tags": ["过渡时期", "新民主主义社会", "阶级构成"]},
    "mzt-2012-24": {"stageIds": ["stage-8"], "eventIds": ["ev-2007"], "meetingIds": ["mtg-2007-17da"], "tags": ["中共十七大", "文化强国", "科学发展观"]},
    "mzt-2013-08": {"stageIds": ["stage-9"], "eventIds": ["ev-2012"], "meetingIds": ["mtg-2012-18da"], "tags": ["中共十八大", "全面建成小康", "翻一番"]},
    "mzt-2013-22": {"stageIds": ["stage-9", "stage-8"], "eventIds": ["ev-2012", "ev-2007"], "meetingIds": ["mtg-2012-18da", "mtg-2007-17da"], "tags": ["中共十八大", "科学发展观", "指导思想"]},
    "mzt-2013-25": {"stageIds": ["stage-8"], "eventIds": ["ev-1992"], "meetingIds": ["mtg-1992-14da"], "tags": ["南方谈话", "社会主义本质", "中共十四大"]},
    "mzt-2013-26": {"stageIds": ["stage-9"], "eventIds": ["ev-2012"], "meetingIds": ["mtg-2012-18da"], "tags": ["中共十八大", "五位一体", "生态文明"]},
    "mzt-2014-05": {"stageIds": ["stage-8", "stage-9"], "eventIds": ["ev-1992", "ev-2013"], "meetingIds": ["mtg-1992-14da", "mtg-2013-183"], "tags": ["中共十四大", "十八届三中全会", "市场决定性作用"]},
    "mzt-2014-06": {"stageIds": ["stage-6", "stage-8"], "eventIds": ["ev-1954"], "meetingIds": ["mtg-1954-npc1"], "tags": ["第一届全国人大", "人民代表大会", "选举制度"]},
    "mzt-2014-22": {"stageIds": ["stage-8"], "eventIds": ["ev-1997", "ev-2013"], "meetingIds": ["mtg-1997-15da"], "tags": ["中共十五大", "基本经济制度", "公有与非公"]},
    "mzt-2014-25": {"stageIds": ["stage-9"], "eventIds": ["ev-2013"], "meetingIds": ["mtg-2013-183"], "tags": ["十八届三中全会", "社会治理", "全面深化改革"]},
    "mzt-2015-06": {"stageIds": ["stage-8"], "eventIds": ["ev-1987"], "meetingIds": ["mtg-1987-13da"], "tags": ["中共十三大", "初级阶段", "邓小平理论"]},
    "mzt-2015-08": {"stageIds": ["stage-8"], "eventIds": ["ev-1997"], "meetingIds": [], "tags": ["香港回归", "一国两制", "1997"]},
    "mzt-2016-06": {"stageIds": ["stage-6", "stage-7"], "eventIds": ["ev-1956"], "meetingIds": ["mtg-1956-8da"], "tags": ["论十大关系", "中共八大", "基本方针"]},
    "mzt-2017-05": {"stageIds": ["stage-6"], "eventIds": ["ev-1953"], "meetingIds": [], "tags": ["过渡时期", "农业合作化", "经济成分"]},
    "mzt-2017-07": {"stageIds": ["stage-9"], "eventIds": ["ev-2012"], "meetingIds": ["mtg-2012-18da"], "tags": ["四个全面", "中共十八大", "全面小康"]},
    "mzt-2018-22": {"stageIds": ["stage-9"], "eventIds": ["ev-2012", "ev-2017"], "meetingIds": ["mtg-2012-18da", "mtg-2017-19da"], "tags": ["全面建成小康", "三大攻坚战", "十八大以来"]},
    "mzt-2019-05": {"stageIds": ["stage-8", "stage-9"], "eventIds": ["ev-1982", "ev-2002", "ev-2017"], "meetingIds": ["mtg-1982-12da", "mtg-2002-16da", "mtg-2017-19da"], "tags": ["理论接力", "十九大", "中国特色社会主义"]},
    "mzt-2019-08": {"stageIds": ["stage-9"], "eventIds": ["ev-2017"], "meetingIds": ["mtg-2017-19da"], "tags": ["中共十九大", "乡村振兴", "三农工作"]},
    "mzt-2019-22": {"stageIds": ["stage-9"], "eventIds": ["ev-2017"], "meetingIds": ["mtg-2017-19da"], "tags": ["中共十九大", "主要矛盾变化", "初级阶段"]},
    "mzt-2020-06": {"stageIds": ["stage-9"], "eventIds": ["ev-2017"], "meetingIds": ["mtg-2017-19da"], "tags": ["中共十九大", "实体经济", "现代化经济体系"]},
    "mzt-2020-07": {"stageIds": ["stage-5", "stage-9"], "eventIds": ["ev-1949"], "meetingIds": ["mtg-1949-zx"], "tags": ["人民政协", "统一战线链", "协商民主"]},
    "mzt-2020-25": {"stageIds": ["stage-9"], "eventIds": ["ev-2013"], "meetingIds": ["mtg-2013-183"], "tags": ["十八届三中全会", "生态文明", "国家公园体制"]},
    "mzt-2020-26": {"stageIds": ["stage-8"], "eventIds": ["ev-1997"], "meetingIds": [], "tags": ["香港回归", "一国两制", "三条底线"]},
    "mzt-2021-07": {"stageIds": ["stage-8"], "eventIds": ["ev-1997"], "meetingIds": ["mtg-1997-15da"], "tags": ["基本经济制度", "中共十五大", "公有制主体"]},
    "mzt-2021-26": {"stageIds": ["stage-9"], "eventIds": ["ev-2017"], "meetingIds": ["mtg-2017-19da"], "tags": ["中共十九大", "统一战线链", "中华民族共同体"]},
    "mzt-2022-05": {"stageIds": ["stage-9"], "eventIds": ["ev-2022"], "meetingIds": ["mtg-2022-20da"], "tags": ["中国式现代化", "共同富裕", "2035目标"]},
    "mzt-2024-05": {"stageIds": ["stage-7"], "eventIds": ["ev-1958"], "meetingIds": [], "tags": ["人民内部矛盾", "建设探索", "1957"]},
    "mzt-2024-06": {"stageIds": ["stage-8", "stage-9"], "eventIds": ["ev-1978", "ev-2013"], "meetingIds": ["mtg-1978-113", "mtg-2013-183"], "tags": ["改革开放", "全面深化改革", "解放生产力"]},
    "mzt-2024-25": {"stageIds": ["stage-9"], "eventIds": ["ev-2022"], "meetingIds": ["mtg-2022-20da"], "tags": ["中共二十大", "中国式现代化", "区域战略"]},
    "mzt-2025-06": {"stageIds": ["stage-8"], "eventIds": ["ev-1987"], "meetingIds": ["mtg-1987-13da"], "tags": ["邓小平理论", "初级阶段", "中共十三大"]},
    "mzt-2025-08": {"stageIds": ["stage-8", "stage-9"], "eventIds": ["ev-2001", "ev-2022"], "meetingIds": ["mtg-2022-20da"], "tags": ["中国式现代化", "加入世贸组织", "高水平开放"]},
    "mzt-2025-22": {"stageIds": ["stage-8", "stage-9"], "eventIds": ["ev-1982", "ev-2002", "ev-2007", "ev-2017"], "meetingIds": ["mtg-1982-12da", "mtg-2002-16da", "mtg-2007-17da", "mtg-2017-19da"], "tags": ["理论接力", "时代主题", "马克思主义中国化"]},

    # --- 思修交叉精选 (5题，覆盖十八届四中全会全面依法治国与二十大法治) ---
    "sx-2016-30": {"stageIds": ["stage-9"], "eventIds": ["ev-2014"], "meetingIds": ["mtg-2014-184"], "tags": ["十八届四中全会", "全面依法治国", "法治体系"]},
    "sx-2018-14": {"stageIds": ["stage-9"], "eventIds": ["ev-2014"], "meetingIds": ["mtg-2014-184"], "tags": ["十八届四中全会", "公正司法", "全面依法治国"]},
    "sx-2020-13": {"stageIds": ["stage-9"], "eventIds": ["ev-2014"], "meetingIds": ["mtg-2014-184"], "tags": ["十八届四中全会", "全面依法治国", "总抓手"]},
    "sx-2023-13": {"stageIds": ["stage-9"], "eventIds": ["ev-2014", "ev-2022"], "meetingIds": ["mtg-2014-184", "mtg-2022-20da"], "tags": ["依宪治国", "十八届四中全会", "中共二十大"]},
    "sx-2024-14": {"stageIds": ["stage-9"], "eventIds": ["ev-2022"], "meetingIds": ["mtg-2022-20da"], "tags": ["中共二十大", "全面依法治国", "党的领导"]},
}


def split_options(text):
    parts = re.split(r"(?:^|\s|\n)([A-D])\s*[.．、]\s*", text)
    opts = {}
    prefix = parts[0].strip()
    for i in range(1, len(parts), 2):
        opts[parts[i]] = parts[i + 1].strip() if i + 1 < len(parts) else ""
    return prefix, opts


def parse_docx(path, subject_name):
    doc = docx.Document(path)
    paras = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    cur_type = "single"
    items = []
    cur = None
    for p in paras:
        if re.match(r"^一、单项选择", p):
            cur_type = "single"
            continue
        if re.match(r"^二、多项选择", p):
            cur_type = "multi"
            continue
        m = re.match(r"^(\d+)\s*[.．、]\s*[（(](\d{4})年第(\d+)题[）)]\s*(.*)$", p, re.S)
        if m:
            if cur:
                items.append(cur)
            stem, opts = split_options(m.group(4).strip())
            cur = {
                "subject": subject_name,
                "year": int(m.group(2)),
                "num": int(m.group(3)),
                "type": cur_type,
                "stem": stem,
                "options": opts,
                "answer": "",
                "analysis": "",
            }
        elif cur:
            am = re.match(r"^(?:【答案】|答\s*[：:])\s*([A-Da-d]+)\s*(.*)$", p, re.S)
            pm = re.match(r"^(?:【解析】|解\s*[：:])\s*(.*)$", p, re.S)
            if am:
                cur["answer"] = am.group(1).upper()
                rest = am.group(2).strip()
                if rest:
                    pm2 = re.match(r"^(?:【解析】|解\s*[：:])\s*(.*)$", rest, re.S)
                    cur["analysis"] = pm2.group(1).strip() if pm2 else rest
            elif pm:
                cur["analysis"] = (cur["analysis"] + "\n" if cur["analysis"] else "") + pm.group(1).strip()
            elif cur["analysis"]:
                cur["analysis"] += "\n" + p
            elif not cur["answer"]:
                pre, opts = split_options(p)
                if opts:
                    if pre and not cur["options"]:
                        cur["stem"] += "\n" + pre
                    elif pre and cur["options"]:
                        last_k = list(cur["options"].keys())[-1]
                        cur["options"][last_k] += " " + pre
                    cur["options"].update(opts)
                else:
                    if cur["options"]:
                        last_k = list(cur["options"].keys())[-1]
                        cur["options"][last_k] += " " + p
                    else:
                        cur["stem"] += "\n" + p
    if cur:
        items.append(cur)
    return items


def extract_valid_ids_from_index():
    with open(INDEX_HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()
    stage_ids = set(re.findall(r'id:\s*"(stage-\d+)"', html))
    exp_ids = set(re.findall(r'id:\s*"(exp-[a-z0-9-]+)"', html))
    ev_ids = set(re.findall(r'id:\s*"(ev-[a-z0-9-]+)"', html))
    mtg_ids = set(re.findall(r'id:\s*"(mtg-[a-z0-9-]+)"', html))
    return stage_ids, exp_ids | ev_ids, mtg_ids


def clean_text(s):
    return re.sub(r"[ \t]+\n", "\n", s).strip()


def main():
    source_dir = sys.argv[1] if len(sys.argv) > 1 else SOURCE_DIR
    if not source_dir or not os.path.isdir(source_dir):
        print("Usage: python3 scripts/build_questions.py <source_docx_dir>  (or set SHIGANG_SOURCE_DIR)", file=sys.stderr)
        sys.exit(1)
    sg = parse_docx(os.path.join(source_dir, "史纲真题2010-2025.docx"), "史纲")
    mzt = parse_docx(os.path.join(source_dir, "毛中特真题2010-2025.docx"), "毛中特交叉")
    sx = parse_docx(os.path.join(source_dir, "思修真题2010-2025.docx"), "思修交叉")

    selected = []
    for q in sg:
        qid = f"sg-{q['year']}-{q['num']:02d}"
        selected.append((qid, q))
    for q in mzt:
        if (q["year"], q["num"]) in CURATED_MZT:
            qid = f"mzt-{q['year']}-{q['num']:02d}"
            selected.append((qid, q))
    for q in sx:
        if (q["year"], q["num"]) in CURATED_SX:
            qid = f"sx-{q['year']}-{q['num']:02d}"
            selected.append((qid, q))

    valid_stages, valid_events, valid_meetings = extract_valid_ids_from_index()
    assert len(valid_stages) == 10, f"Expected 10 stages, got {len(valid_stages)}"
    assert len(valid_meetings) == 32, f"Expected 32 meetings, got {len(valid_meetings)}"

    result = []
    seen_ids = set()
    for qid, q in selected:
        assert qid not in seen_ids, f"Duplicate qid: {qid}"
        seen_ids.add(qid)
        assert qid in NODE_MAPPING, f"Missing NODE_MAPPING for {qid}"
        mapping = NODE_MAPPING[qid]

        opts = {k: clean_text(q["options"].get(k, "")) for k in ["A", "B", "C", "D"]}
        assert all(opts.values()), f"Empty option in {qid}: {opts}"

        ans = "".join(sorted(set(q["answer"])))
        if q["type"] == "single":
            assert len(ans) == 1 and ans in "ABCD", f"Bad single answer in {qid}: {ans}"
        else:
            assert 2 <= len(ans) <= 4 and all(c in "ABCD" for c in ans), f"Bad multi answer in {qid}: {ans}"

        analysis = clean_text(q["analysis"])
        stem = clean_text(q["stem"])
        assert len(stem) >= 15, f"Stem too short in {qid}"
        assert len(analysis) >= 15, f"Analysis too short in {qid}"

        assert mapping["stageIds"], f"Empty stageIds in {qid}"
        for sid in mapping["stageIds"]:
            assert sid in valid_stages, f"Invalid stageId {sid} in {qid}"
        for eid in mapping["eventIds"]:
            assert eid in valid_events, f"Invalid eventId {eid} in {qid}"
        for mid in mapping["meetingIds"]:
            assert mid in valid_meetings, f"Invalid meetingId {mid} in {qid}"

        result.append({
            "id": qid,
            "year": q["year"],
            "num": q["num"],
            "subject": q["subject"],
            "type": q["type"],
            "stem": stem,
            "options": opts,
            "answer": ans,
            "analysis": analysis,
            "stageIds": mapping["stageIds"],
            "eventIds": mapping["eventIds"],
            "meetingIds": mapping["meetingIds"],
            "tags": mapping["tags"],
        })

    # Assert exact counts
    assert len(result) == 151, f"Expected 151 questions, got {len(result)}"
    assert len(NODE_MAPPING) == 151, f"Unused mapping entries: {set(NODE_MAPPING) - seen_ids}"

    # Sort cleanly: year desc, num asc
    result.sort(key=lambda x: (-x["year"], x["num"], x["id"]))

    js_content = (
        "// Auto-generated by scripts/build_questions.py from 2010-2025 real考研真题.\n"
        "// Zero external dependency; works on GitHub Pages and file:// offline.\n"
        "window.EXAM_QUESTIONS = "
        + json.dumps(result, ensure_ascii=False, indent=2)
        + ";\n"
    )
    with open(OUTPUT_JS_PATH, "w", encoding="utf-8") as f:
        f.write(js_content)

    # Coverage report
    print(f"SUCCESS: Wrote {len(result)} questions to {OUTPUT_JS_PATH}")
    print(f"  史纲: {sum(x['subject']=='史纲' for x in result)}, 毛中特交叉: {sum(x['subject']=='毛中特交叉' for x in result)}, 思修交叉: {sum(x['subject']=='思修交叉' for x in result)}")
    print("Stage coverage:")
    for sid in sorted(valid_stages):
        cnt = sum(sid in x["stageIds"] for x in result)
        print(f"  {sid}: {cnt}")
    ev_cov = sum(1 for eid in valid_events if any(eid in x["eventIds"] for x in result))
    mtg_cov = sum(1 for mid in valid_meetings if any(mid in x["meetingIds"] for x in result))
    print(f"Direct event/exp node coverage: {ev_cov} / {len(valid_events)}")
    print(f"Direct meeting coverage: {mtg_cov} / {len(valid_meetings)}")
    uncovered_mtg = sorted(mid for mid in valid_meetings if not any(mid in x["meetingIds"] for x in result))
    print(f"Meetings using stage fallback ({len(uncovered_mtg)}): {uncovered_mtg}")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as e:
        print("ASSERTION FAILED:", e, file=sys.stderr)
        sys.exit(1)
