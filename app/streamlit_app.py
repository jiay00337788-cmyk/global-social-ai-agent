"""Streamlit entry point for the Global Social AI Agent."""

from __future__ import annotations

import json
import os

import streamlit as st
from dotenv import load_dotenv


load_dotenv()


PLATFORMS = ("Instagram", "TikTok", "YouTube", "X")
DEFAULT_SCHEMA = {
    "platform": "",
    "account_url": "",
    "target_market": "",
    "analysis_goal": "",
    "account_positioning": {
        "summary": "",
        "category": "",
        "differentiation": "",
    },
    "core_user_persona": {
        "demographics": "",
        "interests": [],
        "pain_points": [],
        "purchase_or_follow_motivations": [],
    },
    "content_type_analysis": [
        {
            "type": "",
            "role_in_funnel": "",
            "observed_strength": "",
        }
    ],
    "visual_style_analysis": {
        "tone": "",
        "composition": "",
        "brand_consistency": "",
    },
    "viral_content_reasons": [
        {
            "reason": "",
            "evidence_to_collect": "",
            "learning_note": "",
        }
    ],
    "operation_strategy_recommendations": [
        {
            "recommendation": "",
            "priority": "high|medium|low",
            "expected_impact": "",
        }
    ],
    "replicable_learning_value_score": {
        "score": 0,
        "scale": "0-100",
        "rationale": "",
    },
}


st.set_page_config(page_title="Global Social AI Agent", page_icon="🌐", layout="wide")

st.title("🌐 Global Social AI Agent")
st.caption("海外社媒账号分析 AI Agent：结构化拆解账号定位、用户画像、内容策略与可复制价值。")

api_key_configured = bool(os.getenv("OPENAI_API_KEY"))

with st.sidebar:
    st.header("Configuration")
    if api_key_configured:
        st.success("OPENAI_API_KEY is configured.")
    else:
        st.warning("Add OPENAI_API_KEY to your .env file to enable model calls.")

    st.divider()
    st.markdown("### V1 Analysis Scope")
    st.markdown(
        "- 账号定位\n"
        "- 核心用户画像\n"
        "- 内容类型与视觉风格\n"
        "- 爆款原因与运营建议\n"
        "- 可复制学习价值评分"
    )

st.subheader("Account Analysis Workspace")

with st.form("social_analysis_form"):
    col_left, col_right = st.columns(2)

    with col_left:
        platform = st.selectbox("社媒平台", PLATFORMS)
        account_url = st.text_input(
            "账号链接",
            placeholder="https://www.instagram.com/example/",
        )

    with col_right:
        target_market = st.text_input(
            "目标市场",
            placeholder="例如：美国 Gen Z、东南亚美妆用户、欧洲 B2B SaaS 买家",
        )
        analysis_goal = st.text_area(
            "分析目标",
            placeholder="例如：拆解该账号的内容增长方法，并判断是否适合学习复制。",
            height=120,
        )

    submitted = st.form_submit_button("Generate JSON Analysis Brief")

if submitted:
    missing_fields = []
    if not account_url.strip():
        missing_fields.append("账号链接")
    if not target_market.strip():
        missing_fields.append("目标市场")
    if not analysis_goal.strip():
        missing_fields.append("分析目标")

    if missing_fields:
        st.error("请补充以下字段：" + "、".join(missing_fields))
    else:
        analysis_schema = DEFAULT_SCHEMA | {
            "platform": platform,
            "account_url": account_url.strip(),
            "target_market": target_market.strip(),
            "analysis_goal": analysis_goal.strip(),
        }

        st.success("已生成 V1 账号分析 JSON Schema，可接入 AI 后端进行填充。")

        st.markdown("### AI Output JSON Schema")
        st.json(analysis_schema)

        st.markdown("### Agent Prompt Template")
        prompt_template = f"""
你是海外社媒账号分析 AI Agent。请基于用户输入与可获得的账号内容，输出严格 JSON，字段必须符合下方 schema。

输入：
- 社媒平台：{platform}
- 账号链接：{account_url.strip()}
- 目标市场：{target_market.strip()}
- 分析目标：{analysis_goal.strip()}

分析要求：
1. 判断账号定位、品类与差异化。
2. 推断核心用户画像，包括兴趣、痛点、关注或购买动机。
3. 拆解主要内容类型及其在转化漏斗中的角色。
4. 分析视觉风格，包括调性、构图与品牌一致性。
5. 总结爆款内容原因，并标注需要采集的证据。
6. 给出高、中、低优先级运营策略建议。
7. 以 0-100 分评估可复制学习价值，并解释原因。
8. 只输出 JSON，不输出 Markdown 或额外解释。
""".strip()
        st.code(prompt_template, language="markdown")

        st.download_button(
            "Download JSON Schema",
            data=json.dumps(analysis_schema, ensure_ascii=False, indent=2),
            file_name="social_analysis_schema.json",
            mime="application/json",
        )
else:
    st.info("填写账号信息后，生成适用于 AI 后端的结构化 JSON 分析 Schema。")
