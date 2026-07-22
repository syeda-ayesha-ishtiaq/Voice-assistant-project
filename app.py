"""
app.py
Aurora-styled AI Voice Assistant - v5.
Fix in this version: HTML strings are now built as single continuous
lines with NO leading whitespace. Markdown treats any line starting
with 4+ spaces as a literal code block - our previous indented
multi-line f-strings (indented because they were written inside a
for-loop) triggered exactly that, showing raw HTML instead of
rendering it.
"""

import html
import streamlit as st
from audio_recorder_streamlit import audio_recorder
from stt import transcribe_audio_bytes
from llm import get_llm_response
from tts import synthesize_speech
from style import CUSTOM_CSS

st.set_page_config(page_title="Aurora — AI Voice Assistant", page_icon="🎙️", layout="centered")
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ---- Session state ----
if "messages" not in st.session_state:
    st.session_state.messages = []
if "status" not in st.session_state:
    st.session_state.status = "idle"
if "pending_audio" not in st.session_state:
    st.session_state.pending_audio = None
if "last_audio_hash" not in st.session_state:
    st.session_state.last_audio_hash = None

STATUS_LABELS = {
    "idle": "Idle",
    "listening": "Listening",
    "thinking": "Thinking",
    "speaking": "Speaking",
}

# ---- Header (single line per tag, no leading whitespace issues) ----
status_key = st.session_state.status
header_html = (
    '<div class="aurora-header">'
    '<div class="aurora-header-left">'
    '<div class="aurora-avatar">A</div>'
    '<div><div class="aurora-title">Aurora</div>'
    '<div class="aurora-subtitle">AI Voice Assistant</div></div>'
    '</div>'
    '<div class="status-pill-wrap">'
    f'<span class="status-dot {status_key}"></span>'
    f'{STATUS_LABELS[status_key]}'
    '</div>'
    '</div>'
)
st.markdown(header_html, unsafe_allow_html=True)

# ---- Build chat card content as ONE continuous HTML string ----
if not st.session_state.messages:
    card_inner_html = (
        '<div class="aurora-empty-state">'
        '<div class="aurora-empty-title">Say hello to Aurora</div>'
        '<div class="aurora-empty-sub">'
        'Tap the mic below and start talking. Your conversation will appear here.'
        '</div>'
        '</div>'
    )
else:
    bubbles_html = ""
    for msg in st.session_state.messages:
        role_class = "user" if msg["role"] == "user" else "assistant"
        avatar = "🧑" if msg["role"] == "user" else "🤖"
        safe_text = html.escape(msg["content"])
        # Built as ONE continuous string - no newlines, no leading spaces,
        # so Markdown can't misread it as a code block
        bubbles_html += (
            f'<div class="chat-bubble {role_class}">'
            f'<span class="bubble-avatar">{avatar}</span>'
            f'<span class="bubble-text">{safe_text}</span>'
            f'</div>'
        )
    card_inner_html = bubbles_html

st.markdown(f'<div class="aurora-card">{card_inner_html}</div>', unsafe_allow_html=True)

# ---- Dot row ----
st.markdown(
    '<div class="dot-row"><span></span><span></span><span></span><span></span><span></span></div>',
    unsafe_allow_html=True,
)

# ---- Mic button ----
audio_bytes_input = audio_recorder(
    text="",
    icon_size="2x",
    recording_color="#ec4899",
    neutral_color="#3b82f6",
)

# ---- Play audio generated on the PREVIOUS run ----
if st.session_state.pending_audio:
    st.audio(st.session_state.pending_audio, format="audio/wav", autoplay=True)
    st.session_state.pending_audio = None

# ---- Handle a new recording (only if genuinely new) ----
if audio_bytes_input:
    current_hash = hash(audio_bytes_input)

    if current_hash != st.session_state.last_audio_hash:
        st.session_state.last_audio_hash = current_hash

        st.session_state.status = "listening"
        with st.spinner("Listening..."):
            user_text = transcribe_audio_bytes(audio_bytes_input)

        if not user_text:
            st.warning("Couldn't understand that — please try again.")
            st.session_state.status = "idle"
        else:
            st.session_state.messages.append({"role": "user", "content": user_text})

            st.session_state.status = "thinking"
            with st.spinner("Thinking..."):
                response_text = get_llm_response(user_text)

            st.session_state.messages.append({"role": "assistant", "content": response_text})

            st.session_state.status = "speaking"
            with st.spinner("Generating voice..."):
                audio_output = synthesize_speech(response_text)

            st.session_state.pending_audio = audio_output
            st.session_state.status = "idle"
            st.rerun()