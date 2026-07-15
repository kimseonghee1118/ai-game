import random

import streamlit as st

st.set_page_config(page_title="영단어와 BTS", page_icon="📚", layout="centered")

WORDS = [
    {"word": "happy", "meaning": "행복한", "choices": ["슬픈", "행복한", "빠른", "조용한"]},
    {"word": "beautiful", "meaning": "아름다운", "choices": ["아름다운", "어두운", "불행한", "가느다란"]},
    {"word": "travel", "meaning": "여행하다", "choices": ["공부하다", "여행하다", "자다", "먹다"]},
    {"word": "library", "meaning": "도서관", "choices": ["운동장", "교실", "도서관", "병원"]},
    {"word": "delicious", "meaning": "맛있는", "choices": ["맛있는", "차가운", "매운", "쓰린"]},
    {"word": "surprised", "meaning": "놀란", "choices": ["화난", "놀란", "배고픈", "피곤한"]},
    {"word": "exercise", "meaning": "운동", "choices": ["운동", "쇼핑", "요리", "청소"]},
    {"word": "important", "meaning": "중요한", "choices": ["작은", "중요한", "쉬운", "늦은"]},
    {"word": "friendly", "meaning": "친절한", "choices": ["친절한", "무서운", "빠른", "건조한"]},
    {"word": "careful", "meaning": "조심하는", "choices": ["거대한", "조심하는", "배고픈", "지루한"]},
]


def start_game():
    st.session_state.questions = random.sample(WORDS, k=8)
    st.session_state.current_idx = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.feedback = ""


if "questions" not in st.session_state:
    start_game()


st.title("📚 영어 공부 + BTS 소개")
st.write("영단어 게임을 풀고, BTS에 대해서도 알아보세요.")

word_tab, bts_tab = st.tabs(["📖 영단어 게임", "🎤 BTS 소개"])

with word_tab:
    st.subheader("영단어 뜻 맞히기")
    st.write("단어의 뜻을 고르면 점수를 얻어요! 8문제를 맞혀보세요.")

    col1, col2 = st.columns([1, 1])
    with col1:
        st.metric("점수", f"{st.session_state.score}점")
    with col2:
        if st.button("새 게임 시작", use_container_width=True):
            start_game()
            st.rerun()

    if st.session_state.current_idx >= len(st.session_state.questions):
        st.success("게임이 끝났어요!")
        st.write(f"최종 점수: {st.session_state.score}/{len(st.session_state.questions)}")
        if st.button("다시 시작"):
            start_game()
            st.rerun()
        st.stop()

    question = st.session_state.questions[st.session_state.current_idx]
    st.subheader(f"{st.session_state.current_idx + 1}/{len(st.session_state.questions)}")
    st.write(f"문제: {question['word']}")
    st.write("이 단어의 뜻으로 가장 알맞은 것은?")

    options = question["choices"]
    cols = st.columns(2)
    for idx, option in enumerate(options):
        with cols[idx % 2]:
            if st.button(option, key=f"choice_{st.session_state.current_idx}_{idx}"):
                if option == question["meaning"]:
                    st.session_state.score += 1
                    st.session_state.feedback = (
                        f"정답입니다! {question['word']}는 '{question['meaning']}'라는 뜻이에요."
                    )
                else:
                    st.session_state.feedback = (
                        f"아쉽습니다. 정답은 '{question['meaning']}'입니다."
                    )
                st.session_state.answered = True

    if st.session_state.answered:
        st.info(st.session_state.feedback)
        if st.button("다음 문제"):
            st.session_state.current_idx += 1
            st.session_state.answered = False
            st.session_state.feedback = ""
            st.rerun()

with bts_tab:
    st.subheader("BTS를 소개해요")
    st.write("BTS는 한국의 대표적인 보이 그룹입니다. 멤버들은 각자 특별한 매력을 가지고 있어요.")

    st.write("### BTS의 특징")
    st.write("- 멤버들이 서로 협력하며 공연해요.")
    st.write("- 음악과 춤이 모두 멋져요.")
    st.write("- 세계 많은 사람들에게 사랑받고 있어요.")

    st.write("### 멤버")
    members = [
        ("RM", "리더이자 랩과 보컬을 맡아요."),
        ("Jin", "부드러운 보컬로 인기를 얻었어요."),
        ("Suga", "랩 파트로 강한 분위기를 보여줘요."),
        ("J-Hope", "에너지 넘치는 춤과 랩으로 유명해요."),
        ("Jimin", "감미로운 목소리와 섬세한 춤으로 사랑받아요."),
        ("V", "특유의 분위기와 보컬로 큰 인기를 얻고 있어요."),
        ("Jungkook", "실력과 매력이 모두 뛰어난 멤버예요."),
    ]

    for name, intro in members:
        st.markdown(f"- **{name}**: {intro}")

    st.success("BTS는 음악과 자신감, 그리고 열정을 보여주는 그룹입니다!")
