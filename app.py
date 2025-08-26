import streamlit as st

st.set_page_config(page_title="獎金 / P數 / C數 計算器", page_icon="💰", layout="centered")

# ---------- 計算邏輯 ----------
def calc_bonus(amount: float, fx_rate: float):
    base = amount * fx_rate * 0.03

    if amount < 30000:
        rate = 0.10
    elif amount < 100000:
        rate = 0.14
    elif amount < 200000:
        rate = 0.16
    else:
        rate = 0.18

    bonus = base * rate
    p_value = amount / 100
    c_value = amount / 1000
    return bonus, p_value, c_value, rate

# ---------- UI ----------
st.title("💰 獎金 / P數 / C數 計算器")

amount = st.number_input("交易金額", min_value=0, step=1000, value=0)
fx_rate = st.number_input("美元匯率", min_value=0.0, step=0.1, value=30.0)

bonus, p_value, c_value, rate = calc_bonus(amount, fx_rate)

st.subheader("結果")
st.code(
    f"獎金：約 NT$ {bonus:,.0f}\n"
    f"P數：{p_value:,.1f} P\n"
    f"C數：{c_value:,.1f} C",
    language="text",
)

st.caption(f"(使用階梯比率：{rate*100:.1f}%)")

# ⚠️ 提醒
st.info("⚠️ 提醒：以上獎金數字是以三個月為單位計算。如果同一筆資金一年內能運轉 4 次，實際效益約為四倍，這不是死錢。")
