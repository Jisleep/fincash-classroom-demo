import pandas as pd
import streamlit as st

st.set_page_config(page_title="FinCash · 课堂演示", layout="wide")
AP = pd.DataFrame({
    "信息集": ["A 传统年度", "B 加历史现金流", "C 加一季度非现金流", "D 加一季度现金流"],
    "AP": [0.3064, 0.3249, 0.3847, 0.4695],
})
BUDGET = {
    "5%": (425, 257), "10%": (849, 429), "20%": (1697, 661), "30%": (2544, 803),
    "F2 冻结阈值": (2737, 834),
}
EXAMPLES = {
    "演示企业 A": (0.82, "销售回款偏弱", "复核一季报销售回款和应收账龄。"),
    "演示企业 B": (0.55, "存货占用上升", "核对备货、存货周转及主要供应商付款条件。"),
    "演示企业 C": (0.28, "短期现金缓冲较低", "结合现金余额和付款计划复核。"),
    "演示企业 D": (0.13, "当季现金流较稳定", "按常规周期监测现金流及客户集中度。"),
}
TOTAL = 1052
PAGES = ["风险预警总览", "模型研究与评价", "历史风险监测", "企业风险预测与解释", "风险核查管理"]
if 'review_records' not in st.session_state:
    st.session_state.review_records = {}
with st.sidebar:
    st.title("FinCash")
    st.caption("企业经营现金流转负预警")
    page = st.radio("工作台导航", PAGES, label_visibility="collapsed")

st.caption("FINCASH / 课堂演示")
st.title(page)
st.caption("历史统计取自 2024–2025 年正式评价。企业名单、风险评分和核查过程使用虚构示例。")

if page == "风险预警总览":
    for col, (label, value) in zip(st.columns(4), (
        ("历史评价记录", "8,477"), ("实际转负", "1,052"),
        ("年度前 10% 核查", "849 条"), ("名单内捕获", "429 条"),
    )):
        col.metric(label, value)
    st.subheader("一季度现金流带来的预测增量")
    st.bar_chart(AP, x="信息集", y="AP", color="#5AD4E6")
    st.caption("AP 为平均精确率，取值 0–1。按同一批历史评价记录计算。")

elif page == "模型研究与评价":
    st.subheader("四组财务信息逐层比较")
    st.dataframe(AP, use_container_width=True, hide_index=True)
    a, b = st.columns(2)
    a.metric("加入一季度现金流后的 AP 增量", "+0.0848")
    b.metric("最终 LightGBM ROC-AUC", "0.8462")
    st.caption("同一 LightGBM 配置、同一批 8,477 条公司年度记录。来源为项目模型对照汇总表。")

elif page == "历史风险监测":
    choice=st.selectbox("选择年度核查预算或预警规则", tuple(BUDGET), index=1)
    selected, found=BUDGET[choice]
    for col, (label, value) in zip(st.columns(4), (
        ("需核查", f"{selected:,} 条"), ("捕获转负", f"{found:,} 条"),
        ("名单命中率", f"{found/selected:.2%}"), ("转负覆盖率", f"{found/TOTAL:.2%}"),
    )):
        col.metric(label,value)
    st.caption("命中率的分母为该策略的核查数，覆盖率的分母为 1,052 条实际转负。")
    st.subheader("虚构名单 · 核查顺序示例")
    st.dataframe([{"企业": name, "示例风险分": row[0], "关注事项": row[1]} for name,row in EXAMPLES.items()],hide_index=True,use_container_width=True)

elif page == "企业风险预测与解释":
    company=st.selectbox("选择虚构企业", tuple(EXAMPLES))
    score, indicator, detail=EXAMPLES[company]
    st.metric("示例风险分", f"{score:.0%}")
    st.subheader(indicator)
    st.write(detail)
    st.caption("这里展示如何从风险信号进入人工分析。示例分数为预设值。")

else:
    company=st.selectbox("选择虚构企业",tuple(EXAMPLES))
    state=st.selectbox("核查状态",["待核查","核查中","已完成"])
    if st.button("保存演示状态",type="primary"):
        st.session_state.review_records[company]=state
        st.success("已保存到当前浏览器会话。")
    if st.session_state.review_records:
        st.dataframe([{"企业": name,"状态": status} for name,status in st.session_state.review_records.items()],hide_index=True,use_container_width=True)
