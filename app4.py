import streamlit as st
import random
import re

# --- スマホ向けフォントサイズ調整 ---
st.markdown("""
<style>
    .css-18e3th9 { font-size: 1.2rem; }
    .stTextInput>div>div>input { font-size: 1.2rem; }
    .stCheckbox>label { font-size: 1.1rem; }
</style>
""", unsafe_allow_html=True)

st.title("モヤモヤ変換アプリ（改良版）")

# --- セッションステートで語録保持 ---
if "when_stock" not in st.session_state:
    st.session_state.when_stock = ["8年前", "紀元前", "テスト中", "未来の金曜日", "朝ごはんの前"]
if "where_stock" not in st.session_state:
    st.session_state.where_stock = ["火星", "体育館", "夢の中", "砂漠", "図書館"]
if "who_stock" not in st.session_state:
    st.session_state.who_stock = ["タナカ", "カトウ", "スズキ", "サトウ", "アイウエオ"]
if "what_stock" not in st.session_state:
    st.session_state.what_stock = ["走り回った", "ジャンプした", "踊り出した", "寝落ちした", "告白した"]

# --- 入力フォーム ---
st.subheader("文章を分けて入力してください")

when_input = st.text_input("いつ（例：昨日の夜）")
where_input = st.text_input("どこ（例：駅前）")
who_input = st.text_input("だれ（任意・カタカナ推奨）")
if who_input and not re.fullmatch(r"[ァ-ヶー]*", who_input):
    st.error("⚠️『だれ』はカタカナで入力してください")
    who_input = ""
what_input = st.text_input("なにをする（例：財布を落とした）")

# --- 変換除外チェック ---
st.subheader("変換しない部分を選択できます")
options = ["いつ", "どこ", "だれ", "なにをする"]
exclude = st.multiselect("変換しない項目", options)

# --- ボタン ---
if st.button("変換！"):
    if not (when_input or where_input or who_input or what_input):
        st.warning("少なくとも1つは入力してください！")
    else:
        result_parts = {}

        # いつ
        if when_input:
            if "いつ" in exclude:
                result_parts["いつ"] = when_input
            else:
                st.session_state.when_stock.append(when_input)
                result_parts["いつ"] = random.choice(st.session_state.when_stock)

        # どこ
        if where_input:
            if "どこ" in exclude:
                result_parts["どこ"] = where_input
            else:
                st.session_state.where_stock.append(where_input)
                result_parts["どこ"] = random.choice(st.session_state.where_stock)

        # だれ
        if who_input:
            if "だれ" in exclude:
                result_parts["だれ"] = who_input
            else:
                st.session_state.who_stock.append(who_input)
                result_parts["だれ"] = random.choice(st.session_state.who_stock)

        # なにをする
        if what_input:
            if "なにをする" in exclude:
                result_parts["なにをする"] = what_input
            else:
                st.session_state.what_stock.append(what_input)
                result_parts["なにをする"] = random.choice(st.session_state.what_stock)

        # --- 助詞自動選択（が／に） ---
        verbs_need_target = ["渡す", "教える", "告白する", "プレゼントする"]
        final_sentence = ""

        final_sentence = " ".join([
            result_parts.get("いつ", ""),
            result_parts.get("どこ", "") + "で" if "どこ" in result_parts else "",
            result_parts.get("だれ", "") + "が" if "だれ" in result_parts else "",
            result_parts.get("なにをする", "")
        ]).strip()

        st.success(f"変換結果: {final_sentence.strip()}")