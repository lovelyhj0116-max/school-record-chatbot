import streamlit as st
import requests

st.set_page_config(
    page_title="학업성적 기재 도우미",
    page_icon="📚",
    layout="wide"
)

API_KEY = st.secrets["DIFY_API_KEY"]
API_URL = "https://api.dify.ai/v1/chat-messages"

if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = ""
if "quick_query" not in st.session_state:
    st.session_state.quick_query = None

def ask_dify(query):
    try:
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }
        body = {
            "query": query,
            "conversation_id": st.session_state.conversation_id,
            "response_mode": "blocking",
            "user": "teacher",
            "inputs": {}
        }
        response = requests.post(
            API_URL,
            headers=headers,
            json=body,
            timeout=30
        )
        print(f"상태코드: {response.status_code}")
        print(f"응답내용: {response.text}")

        data = response.json()
        st.session_state.conversation_id = \
            data.get("conversation_id", "")
        return data.get("answer", "답변을 가져올 수 없습니다.")
    except requests.exceptions.Timeout:
        return "⚠️ 응답 시간이 초과되었습니다. 다시 시도해주세요."
    except Exception as e:
        return f"⚠️ 오류가 발생했습니다: {str(e)}"

with st.sidebar:
    st.title("📚 생활기록부 및 학업성적 기재 도우미")
    st.caption(
        "생활기록부 기재요령 · 경기도 지침 · "
        "학교 규정 기반 Q&A"
    )
    st.divider()

    st.subheader("⚡ 빠른 질문")

    if st.button("🔢 글자 수 제한", use_container_width=True):
        st.session_state.quick_query = \
            "생활기록부 항목별 글자 수 제한이 어떻게 돼?"

    if st.button("📊 금성초등학교 학업성적관리규정", use_container_width=True):
        st.session_state.quick_query = \
            "금성초등학교 학업성적관리규정을 알려줘"

    if st.button("🚫 기재 금지 표현", use_container_width=True):
        st.session_state.quick_query = \
            "생활기록부에 기재하면 안 되는 표현은?"

    if st.button("📅 행동특성 작성법", use_container_width=True):
        st.session_state.quick_query = \
            "행동특성 및 종합의견 작성 방법을 알려줘"

    st.divider()

    if st.button("🔄 새 대화 시작", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_id = ""
        st.session_state.quick_query = None
        st.rerun()

    st.divider()
    st.warning(
        "⚠️ 본 챗봇은 참고용입니다.\n\n"
        "최종 기재 판단은 반드시 "
        "담당 교사가 해야 합니다."
    )

st.title("📚 생활기록부 및 학업성적 기재 도우미")
st.caption(
    "생활기록부 기재요령 · 경기도 학업성적관리지침 · "
    "학교 규정을 기반으로 답변합니다"
)
st.divider()

if not st.session_state.messages:
    st.info(
        "👋 안녕하세요! 생활기록부 및 학업성적 기재요령에 대해 "
        "궁금한 점을 질문해주세요.\n\n"
        "왼쪽 빠른 질문 버튼을 활용하거나 "
        "직접 질문을 입력하실 수 있습니다."
    )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if st.session_state.quick_query:
    query = st.session_state.quick_query
    st.session_state.quick_query = None

    st.session_state.messages.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.write(query)

    with st.chat_message("assistant"):
        with st.spinner("답변 생성 중..."):
            answer = ask_dify(query)
        st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

if prompt := st.chat_input("기재요령에 대해 질문하세요"):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("답변 생성 중..."):
            answer = ask_dify(prompt)
        st.write(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )