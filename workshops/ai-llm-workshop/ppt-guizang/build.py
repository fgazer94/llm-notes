#!/usr/bin/env python3
"""Build AI LLM Workshop deck — guizang Style A (杂志风) + 靛蓝瓷主题."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENDOR = ROOT.parent / "_vendor/guizang-ppt-skill"
TEMPLATE = VENDOR / "assets/template.html"
OUT = ROOT / "index.html"
IMAGES = ROOT / "images"
REF_RAG = ROOT.parent / "ppt/static/ref/C1-2-RAG.png"

DECK_TITLE = "一条销售线索走完 LLM 栈"
THEME_NAME = "靛蓝瓷 · Indigo Porcelain"
TOTAL = 22

THEME_ROOT = """
    --ink:#0a1f3d;
    --ink-rgb:10,31,61;
    --paper:#f1f3f5;
    --paper-rgb:241,243,245;
    --paper-tint:#e4e8ec;
    --ink-tint:#152a4a;
"""


def chrome_bar(n: int, left: str, tag: str = "") -> str:
    tag_s = f" · {tag}" if tag else ""
    return f"""  <div class="chrome">
    <div>{left}</div>
    <div>{n:02d} / {TOTAL:02d}{tag_s}</div>
  </div>"""


def foot_bar(left: str, right: str = "— · —") -> str:
    # 必须闭合 </section>，否则后续页嵌套进第一页，翻页后几屏会空白
    return f"""  <div class="foot">
    <div>{left}</div>
    <div>{right}</div>
  </div>
</section>
"""


def slide_open(n: int, theme: str, animate: str = "") -> str:
    anim = f' data-animate="{animate}"' if animate else ""
    return f'<section class="slide {theme}"{anim}>\n'


def stat_cards(cards: list[tuple[str, str, str]]) -> str:
    parts = []
    for label, nb, note in cards:
        parts.append(
            f"""      <div class="stat-card" data-anim>
        <div class="stat-label">{label}</div>
        <div class="stat-nb">{nb}</div>
        <div class="stat-note">{note}</div>
      </div>"""
        )
    if len(cards) >= 6:
        grid = "grid-6"
    elif len(cards) == 3:
        grid = "grid-3"
    else:
        grid = "grid-4"
    return f"""    <div class="{grid}" style="margin-top:5vh">\n{chr(10).join(parts)}\n    </div>"""


def pipeline_block(label: str, steps: list[tuple[str, str, str]]) -> str:
    step_html = []
    for nb, title, desc in steps:
        step_html.append(
            f"""        <div class="step" data-anim="step">
          <div class="step-nb">{nb}</div>
          <div class="step-title">{title}</div>
          <div class="step-desc">{desc}</div>
        </div>"""
        )
    cols = len(steps)
    return f"""    <div class="pipeline-section">
      <div class="pipeline-label">{label}</div>
      <div class="pipeline" style="grid-template-columns:repeat({cols},1fr)">
{chr(10).join(step_html)}
      </div>
    </div>"""


def compare_cols(left: tuple, right: tuple, left_dim: bool = True) -> str:
    l_k, l_h, l_items = left
    r_k, r_h, r_items = right
    l_style = "padding:3vh 2vw;border-left:3px solid currentColor;opacity:.55" if left_dim else "padding:3vh 2vw;border-left:3px solid currentColor"
    l_ul = "".join(f"<li>{x}</li>" for x in l_items)
    r_ul = "".join(f"<li>{x}</li>" for x in r_items)
    return f"""    <div class="grid-2-6-6" style="gap:5vw 4vh;margin-top:4vh">
      <div data-anim="left" style="{l_style}">
        <div class="kicker" style="opacity:.9">{l_k}</div>
        <h3 class="h-md" style="margin-top:2vh">{l_h}</h3>
        <ul style="margin-top:3vh;padding-left:1.2em;display:flex;flex-direction:column;gap:1.4vh;font-family:var(--sans-zh);font-size:max(15px,1.1vw);line-height:1.55">{l_ul}</ul>
      </div>
      <div data-anim="right" style="padding:3vh 2vw;border-left:3px solid currentColor">
        <div class="kicker" style="opacity:.9">{r_k}</div>
        <h3 class="h-md" style="margin-top:2vh">{r_h}</h3>
        <ul style="margin-top:3vh;padding-left:1.2em;display:flex;flex-direction:column;gap:1.4vh;font-family:var(--sans-zh);font-size:max(15px,1.1vw);line-height:1.55">{r_ul}</ul>
      </div>
    </div>"""


def build_slides() -> str:
    s: list[str] = []

    # 01 封面
    s.append(slide_open(1, "hero dark", "hero"))
    s.append(chrome_bar(1, f"AI LLM Workshop · {THEME_NAME}", "OPEN"))
    s.append("""  <div class="frame" style="display:grid;gap:4vh;align-content:center;min-height:78vh">
    <div class="kicker" data-anim>Vol.01 · 企业技术分享</div>
    <h1 class="h-hero" data-anim>一条销售线索<br/>走完 LLM 栈</h1>
    <h2 class="h-sub" data-anim>短前史 · 概念讲透 · RAG 演示 · Harness 收束</h2>
    <p class="lead" style="max-width:58vw" data-anim>
      跟住同一条营销线索：从 CRM 建档到成交复盘。主线页必讲；备料页可跳。
    </p>
    <div class="meta-row" data-anim>
      <span>90 min</span><span>·</span><span>靛蓝瓷</span><span>·</span><span>杂志风 Deck</span>
    </div>
  </div>
""")
    s.append(foot_bar("开场 · Cover", "→ swipe"))

    # 02 主链
    s.append(slide_open(2, "light"))
    s.append(chrome_bar(2, "Case · 销售线索", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>主故事链</div>
    <h2 class="h-xl" data-anim>人在系统间搬信息</h2>
    <p class="lead" style="margin-top:3vh;max-width:62vw" data-anim>
      获客 → 跟进 → 报价/方案 → 折扣审批 → 回款复盘。LLM 栈解决：怎么说清、怎么有据、怎么办事、怎么敢投产。
    </p>
    <div class="callout" style="margin-top:6vh" data-anim>
      CRM、邮件、网盘、OA、BI —— 接的是现有系统，不是绿field。
      <div class="callout-src">— 技术部讨论前提</div>
    </div>
  </div>
""")
    s.append(foot_bar("Page 02 · 主链"))

    # 03 线索五步
    s.append(slide_open(3, "dark", "pipeline"))
    s.append(chrome_bar(3, "Case · 泳道", "MAIN"))
    s.append("""  <div class="frame">
    <div class="kicker">五步 · 业务泳道</div>
    <h2 class="h-xl">一条线索怎么走</h2>
""")
    s.append(
        pipeline_block(
            "销售主链",
            [
                ("01", "线索进店", "CRM 建档"),
                ("02", "查互动报价", "邮件·价目·工单"),
                ("03", "写方案", "价目 PDF + 制度"),
                ("04", "折扣审批", "规则 + OA"),
                ("05", "成交复盘", "→ 下一代技术"),
            ],
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 03 · 泳道"))

    # 04 GPS
    s.append(slide_open(4, "light"))
    s.append(chrome_bar(4, "GPS · 进化", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>全场地图</div>
    <h2 class="h-xl" data-anim>短前史 → 长 LLM 栈</h2>
    <p class="lead" style="margin-bottom:4vh" data-anim>重心在 L 段；撞墙才出现下一代概念。</p>
""")
    s.append(
        stat_cards(
            [
                ("P0", "数字化", "数据在 silo"),
                ("P1", "规则", "写不完"),
                ("P3", "Embedding", "RAG 地基"),
                ("L7", "RAG", "检索+引用"),
                ("L10", "ReAct", "办事循环"),
                ("L16", "Harness", "敢投产"),
            ]
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 04 · GPS"))

    # 05 Part 0 幕封
    s.append(slide_open(5, "hero light", "hero"))
    s.append(chrome_bar(5, "Part 0 · 前史", "MAIN"))
    s.append("""  <div class="frame" style="display:grid;gap:6vh;align-content:center;min-height:78vh">
    <div class="kicker" data-anim>Act 0</div>
    <h1 class="h-hero" style="font-size:8.5vw" data-anim>短前史</h1>
    <p class="lead" style="max-width:52vw" data-anim>~12 min · 只回答「为何需要通用语言接口」</p>
  </div>
""")
    s.append(foot_bar("第一幕引子"))

    # 06 P0-P3
    s.append(slide_open(6, "dark"))
    s.append(chrome_bar(6, "P0–P3 · 撞墙", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>铺垫</div>
    <h2 class="h-xl" data-anim>四格收束到 Embedding</h2>
""")
    s.append(
        stat_cards(
            [
                ("P0", "数字化", "人仍在搬运"),
                ("P1", "规则", "可审计但写不完"),
                ("P2", "ML 烟囱", "一任务一模型"),
                ("P3", "Embedding", "相似价目 → RAG"),
            ]
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 06 · 前史"))

    # 07 Part 1 幕封
    s.append(slide_open(7, "hero dark", "hero"))
    s.append(chrome_bar(7, "Part 1 · LLM", "MAIN"))
    s.append("""  <div class="frame" style="display:grid;gap:6vh;align-content:center;min-height:78vh">
    <div class="kicker" data-anim>Act 1</div>
    <h1 class="h-hero" style="font-size:8.5vw" data-anim>LLM 时代</h1>
    <p class="lead" style="max-width:55vw" data-anim>~58 min · GPT-3 → RAG → ReAct → Thinking → Skills → Harness → MCP</p>
  </div>
""")
    s.append(foot_bar("第二幕引子"))

    # 08 L2-L4
    s.append(slide_open(8, "light"))
    s.append(chrome_bar(8, "L2–L4 · 接口", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>语言核心</div>
    <h2 class="h-xl" data-anim>API · 对齐 · Prompt</h2>
""")
    s.append(
        stat_cards(
            [
                ("L2", "GPT-3", "Few-shot 归纳邮件"),
                ("L3", "ChatGPT", "听指令、无企业价目"),
                ("L4", "Prompt", "Token·Context·约束"),
            ]
        )
    )
    s.append("""    <p class="lead" style="margin-top:5vh;max-width:58vw" data-anim>撞墙：不知道 Q2 价目 → 必须 RAG + Tool。</p>
  </div>
""")
    s.append(foot_bar("Page 08 · Prompt"))

    # 09 幻觉
    s.append(slide_open(9, "dark", "directional"))
    s.append(chrome_bar(9, "L5 · 幻觉", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>边界</div>
    <h2 class="h-xl" style="margin-bottom:2vh" data-anim>平均答案 ≠ 你们政策</h2>
""")
    s.append(
        compare_cols(
            (
                "裸模型",
                "像见过很多公司",
                ["海外住宿标准？", "无章节引用", "不可审计"],
            ),
            (
                "企业要求",
                "有据且可验证",
                ["检索价目/制度", "Citation 必填", "仍不能代替 OA"],
            ),
            left_dim=True,
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 09 · 幻觉"))

    # 10 RAG
    s.append(slide_open(10, "light", "pipeline"))
    s.append(chrome_bar(10, "L6–L7 · RAG", "MAIN"))
    s.append("""  <div class="frame">
    <div class="kicker">记忆 · 检索增强</div>
    <h2 class="h-xl">先检索，再生成</h2>
""")
    s.append(
        pipeline_block(
            "RAG 管线",
            [
                ("1", "意图", "实体"),
                ("2", "Embed", "Query"),
                ("3", "召回", "Hybrid"),
                ("4", "Rerank", "精排"),
                ("5", "Context", "组装"),
                ("6", "生成", "Citation"),
            ],
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 10 · RAG"))

    # 11 Palantir 备料
    s.append(slide_open(11, "dark", "directional"))
    s.append(chrome_bar(11, "Ontology · RAG", "备料"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>相关概念 · 可跳</div>
    <h2 class="h-xl" style="margin-bottom:2vh" data-anim>对象语义 vs 文档 RAG</h2>
""")
    s.append(
        compare_cols(
            (
                "Palantir / Ontology",
                "CRM 对象图",
                ["客户·商机·合同", "Action 可审计", "AIP 绑权限"],
            ),
            (
                "RAG",
                "价目/制度 PDF",
                ["Chunk + 向量", "强制引用", "Dify 常做 PoC"],
            ),
            left_dim=False,
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 11 · Palantir", "备料"))

    # 12 知道≠能办
    s.append(slide_open(12, "hero dark", "quote"))
    s.append(chrome_bar(12, "L8 · 边界", "MAIN"))
    s.append("""  <div class="frame" style="display:grid;gap:5vh;align-content:center;min-height:78vh">
    <div class="kicker" data-anim>Quote</div>
    <blockquote style="font-family:var(--serif-zh);font-weight:700;font-size:5.4vw;line-height:1.22;letter-spacing:-.01em;max-width:72vw">
      <span data-anim="line" style="display:block">「知道」</span>
      <span data-anim="line" style="display:block">不等于「能办」。</span>
    </blockquote>
    <p class="lead" style="max-width:55vw;opacity:.75" data-anim>
      RAG 解决有据问答；建跟进、提交审批 → Function Call / Agent。
    </p>
  </div>
""")
    s.append(foot_bar("Page 12 · 边界"))

    # 13 Function Call
    s.append(slide_open(13, "light", "directional"))
    s.append(chrome_bar(13, "L9 · Tool", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>行动</div>
    <h2 class="h-xl" style="margin-bottom:2vh" data-anim>结构化调 API</h2>
""")
    s.append(
        compare_cols(
            ("纯聊天", "只会说", ["不能查 CRM", "不能建跟进"]),
            ("Function Call", "JSON Schema", ["get_crm_interactions", "search_price_book", "结果进 Context"]),
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 13 · Tool"))

    # 14 ReAct
    s.append(slide_open(14, "dark", "pipeline"))
    s.append(chrome_bar(14, "L10 · ReAct", "MAIN"))
    s.append("""  <div class="frame">
    <div class="kicker">Agent 循环</div>
    <h2 class="h-xl">Thought → Action → Observation</h2>
""")
    s.append(
        pipeline_block(
            "ReAct",
            [
                ("1", "Reason", "查 CRM"),
                ("2", "Act", "调 Tool"),
                ("3", "Observe", "改查邮件"),
                ("4", "Act", "起草方案"),
                ("5", "Observe", "提交 OA"),
            ],
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 14 · ReAct"))

    # 15 Thinking
    s.append(slide_open(15, "light", "directional"))
    s.append(chrome_bar(15, "L11 · Thinking", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>推理模型</div>
    <h2 class="h-xl" style="margin-bottom:2vh" data-anim>外挂循环 vs 内化推理</h2>
""")
    s.append(
        compare_cols(
            ("ReAct", "通用模型+循环", ["每步可观测", "Tool 链"]),
            ("R1 / o1", "内化长推理", ["多条件折扣", "DeepSeek 可私有化"]),
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 15 · R1"))

    # 16 备料六格 - use grid-3-3 with text panels instead of images
    s.append(slide_open(16, "dark"))
    s.append(chrome_bar(16, "概念备料", "备料"))
    s.append("""  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>相关概念 · 可跳</div>
    <h2 class="h-xl" data-anim>框架与产品</h2>
    <div class="grid-3-3" style="margin-top:4vh">
      <div class="callout" data-anim style="min-height:18vh"><strong>LangGraph</strong><br/>图状态机编排</div>
      <div class="callout" data-anim style="min-height:18vh"><strong>CrewAI</strong><br/>角色分工</div>
      <div class="callout" data-anim style="min-height:18vh"><strong>Dify</strong><br/>低代码 PoC</div>
      <div class="callout" data-anim style="min-height:18vh"><strong>OpenClaw</strong><br/>飞书养龙虾</div>
      <div class="callout" data-anim style="min-height:18vh"><strong>DeepSeek R1</strong><br/>推理权重</div>
      <div class="callout" data-anim style="min-height:18vh"><strong>GraphRAG</strong><br/>图+文档</div>
    </div>
  </div>
""")
    s.append(foot_bar("Page 16 · 备料", "可跳过"))

    # 17 Skills stack
    s.append(slide_open(17, "light"))
    s.append(chrome_bar(17, "L12–L14 · 企业栈", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>投产栈</div>
    <h2 class="h-xl" data-anim>Skills · Context · Harness</h2>
""")
    s.append(
        stat_cards(
            [
                ("L12", "Skills", "能力包版本化"),
                ("L13", "Context Eng", "RAG+Tool+记忆"),
                ("L14", "Harness", "权限·HITL·评测"),
            ]
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 17 · Harness"))

    # 18 MCP
    s.append(slide_open(18, "dark", "directional"))
    s.append(chrome_bar(18, "L15 · MCP", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>协议</div>
    <h2 class="h-xl" style="margin-bottom:2vh" data-anim>企业工具插头</h2>
""")
    s.append(
        compare_cols(
            ("N 套适配", "每系统一套", ["换模型重做", "维护成本高"]),
            ("MCP Server", "标准插头", ["CRM+OA", "Tools/Resources", "审批在 Harness"]),
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 18 · MCP"))

    # 19 OpenClaw 备料
    s.append(slide_open(19, "light", "directional"))
    s.append(chrome_bar(19, "龙虾 · Harness", "备料"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>相关概念 · 可跳</div>
    <h2 class="h-xl" style="margin-bottom:2vh" data-anim>个人助理 vs 企业投产</h2>
""")
    s.append(
        compare_cols(
            (
                "OpenClaw",
                "飞书/微信",
                ["起草邮件 OK", "高权限风险", "≠ 改 CRM 正式数据"],
            ),
            (
                "Harness",
                "企业路径",
                ["折扣须人批", "trace/回归", "MCP 接 CRM"],
            ),
            left_dim=True,
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 19 · 龙虾", "备料"))

    # 20 L1-L2-L3
    s.append(slide_open(20, "dark"))
    s.append(chrome_bar(20, "L16 · 治理", "MAIN"))
    s.append("""  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>落地分层</div>
    <h2 class="h-xl" data-anim>L1 / L2 / L3</h2>
""")
    s.append(
        stat_cards(
            [
                ("L1", "个人", "邮件/纪要"),
                ("L2", "部门", "价目 RAG"),
                ("L3", "流程", "必须 Harness"),
            ]
        )
    )
    s.append("  </div>\n")
    s.append(foot_bar("Page 20 · 治理"))

    # 21 演示
    img = "images/21-rag-demo.png"
    s.append(slide_open(21, "light"))
    s.append(chrome_bar(21, "Demo · RAG", "MAIN"))
    s.append(f"""  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex;flex-direction:column;justify-content:space-between;gap:3vh">
      <div>
        <div class="kicker" data-anim>演示</div>
        <h2 class="h-xl" data-anim>裸 LLM vs RAG</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          同一问题：海外住宿标准或 Q2 折扣条款。左侧胡编，右侧带章节引用。
        </p>
      </div>
      <div class="callout" data-anim>
        演示后回到 Harness：改价须审批，不能因聊天顺畅就投产。
        <div class="callout-src">— 建议现场 8 min</div>
      </div>
    </div>
    <figure class="frame-img r-16x10" data-anim style="margin-top:7vh">
      <img src="{img}" alt="RAG 检索增强示意图">
      <figcaption class="img-cap">RAG · 检索 + 引用</figcaption>
    </figure>
  </div>
""")
    s.append(foot_bar("Page 21 · 演示"))

    # 22 收束
    s.append(slide_open(22, "hero dark", "quote"))
    s.append(chrome_bar(22, "Close · 收束", "MAIN"))
    s.append("""  <div class="frame" style="display:grid;gap:6vh;align-content:center;min-height:78vh">
    <div class="kicker" data-anim>Takeaway</div>
    <blockquote style="font-family:var(--serif-zh);font-weight:700;font-size:5vw;line-height:1.2;max-width:75vw">
      <span data-anim="line" style="display:block">有据 · 办事 ·</span>
      <span data-anim="line" style="display:block">敢投产。</span>
    </blockquote>
    <p class="lead" style="max-width:58vw;opacity:.8" data-anim>
      对象在 CRM，文档用 RAG；ReAct + R1；龙虾/Dify 是 PoC 现象。完整概念见 CONCEPT-COVERAGE.md。
    </p>
    <div class="meta-row" data-anim>
      <span>谢谢</span><span>·</span><span>靛蓝瓷</span><span>·</span><span>杂志风</span>
    </div>
  </div>
""")
    s.append(foot_bar("完 · END", "→"))

    return "\n".join(s) + "\n"


def apply_theme(tpl: str) -> str:
    pattern = r"    --ink:#[0-9a-fA-F]+;\s*\n    --ink-rgb:[^;]+;\s*\n    --paper:#[0-9a-fA-F]+;\s*\n    --paper-rgb:[^;]+;\s*\n    --paper-tint:#[0-9a-fA-F]+;\s*\n    --ink-tint:#[0-9a-fA-F]+;"
    replacement = THEME_ROOT.strip()
    new_tpl, n = re.subn(pattern, replacement, tpl, count=1)
    if n != 1:
        raise SystemExit(f"Failed to apply {THEME_NAME} theme to :root")
    return new_tpl


def main() -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    assets_dir = ROOT / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    motion_src = VENDOR / "assets" / "motion.min.js"
    if motion_src.is_file():
        shutil.copy2(motion_src, assets_dir / "motion.min.js")

    if REF_RAG.is_file():
        shutil.copy2(REF_RAG, IMAGES / "21-rag-demo.png")

    tpl = TEMPLATE.read_text(encoding="utf-8")
    tpl = apply_theme(tpl)
    tpl = tpl.replace(
        "[必填] 替换为 PPT 标题 · Deck Title",
        f"{DECK_TITLE} · AI LLM Workshop",
    )
    if "[必填]" in tpl:
        tpl = tpl.replace("[必填]", DECK_TITLE, 1)

    start = tpl.find("<!-- SLIDES_HERE")
    end = tpl.find("</div>\n\n<div id=\"nav\">")
    if start < 0 or end < 0:
        raise SystemExit("SLIDES insertion markers not found in template.html")

    slides_html = build_slides()
    injection = f"""<!-- SLIDES · Style A 杂志风 · {THEME_NAME} · {TOTAL} pages -->
{slides_html}
"""
    tpl = tpl[:start] + injection + tpl[end:]
    OUT.write_text(tpl, encoding="utf-8")
    print(f"Wrote {OUT} ({TOTAL} slides · Style A · {THEME_NAME})")


if __name__ == "__main__":
    main()
