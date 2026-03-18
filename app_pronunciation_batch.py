
import streamlit as st
from gtts import gTTS
import tempfile
import os

st.set_page_config(page_title="Pronunciation Player")
st.title("Pronunciation Player")

# =============================
# 入力
# =============================
texts = []
for i in range(30):
    t = st.text_input(f"{i+1}", key=f"text_{i}")
    if t.strip():
        texts.append(t.strip())

# =============================
# 状態管理
# =============================
if "audio_items" not in st.session_state:
    st.session_state.audio_items = []

if "active_index" not in st.session_state:
    st.session_state.active_index = None

# =============================
# 音声生成
# =============================
def create_tts(text):
    tts = gTTS(text=text, lang="en")
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tmp.close()
    tts.save(tmp.name)
    return tmp.name

# =============================
# リスト作成
# =============================
if st.button("リスト作成"):

    # 古いファイル削除
    for item in st.session_state.audio_items:
        if os.path.exists(item["path"]):
            try:
                os.remove(item["path"])
            except:
                pass

    st.session_state.audio_items = []
    st.session_state.active_index = None

    if not texts:
        st.warning("入力してください")
    else:
        for text in texts:
            path = create_tts(text)
            st.session_state.audio_items.append({
                "text": text,
                "path": path
            })

        st.success("準備完了")

# =============================
# 再生UI（単語クリック）
# =============================
if st.session_state.audio_items:

    st.write("### 単語リスト")

    for i, item in enumerate(st.session_state.audio_items):

        # =============================
        # 単語そのものをボタンにする
        # =============================
        if st.button(item["text"], key=f"word_{i}"):

            st.session_state.active_index = i

        # =============================
        # 選択された単語だけ再生
        # =============================
        if st.session_state.active_index == i:
            st.audio(item["path"])

# =============================
# スタイル（フォント大きく）
# =============================
st.markdown("""
<style>
button[kind="secondary"] {
    font-size: 22px !important;
    padding: 10px !important;
}
</style>
""", unsafe_allow_html=True)
