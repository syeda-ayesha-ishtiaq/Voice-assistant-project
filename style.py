"""
style.py
Aurora-inspired dark theme - v3.
Chat bubbles are now custom HTML (not st.chat_message), so they can be
nested INSIDE the .aurora-card div properly - see app.py for why.
"""

CUSTOM_CSS = """
<style>
    .stApp {
        background:
            radial-gradient(ellipse 900px 600px at 10% 0%, rgba(124, 58, 237, 0.35), transparent 60%),
            radial-gradient(ellipse 900px 600px at 90% 0%, rgba(20, 184, 166, 0.25), transparent 60%),
            radial-gradient(ellipse 700px 500px at 50% 100%, rgba(219, 39, 119, 0.15), transparent 60%),
            #0a0a12;
        color: #e5e7eb;
    }

    #MainMenu, footer, header { visibility: hidden; }

    .block-container {
        padding-top: 2rem;
        max-width: 780px;
    }

    /* ---------- Header ---------- */
    .aurora-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 28px;
    }
    .aurora-header-left { display: flex; align-items: center; gap: 12px; }
    .aurora-avatar {
        width: 40px; height: 40px; border-radius: 12px;
        background: linear-gradient(135deg, #a855f7, #ec4899);
        display: flex; align-items: center; justify-content: center;
        font-weight: 700; font-size: 18px; color: white; flex-shrink: 0;
    }
    .aurora-title { font-size: 19px; font-weight: 700; color: #f9fafb; line-height: 1.2; }
    .aurora-subtitle { font-size: 13px; color: #9ca3af; line-height: 1.2; }

    .status-pill-wrap {
        display: flex; align-items: center; gap: 6px;
        padding: 6px 14px; border-radius: 20px;
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.08);
        font-size: 13px; color: #d1d5db;
    }
    .status-dot { width: 7px; height: 7px; border-radius: 50%; background: #9ca3af; }
    .status-dot.listening { background: #22d3ee; box-shadow: 0 0 8px #22d3ee; }
    .status-dot.speaking { background: #ec4899; box-shadow: 0 0 8px #ec4899; }
    .status-dot.thinking { background: #a855f7; box-shadow: 0 0 8px #a855f7; }

    /* ---------- Chat card ---------- */
    .aurora-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 28px;
        min-height: 320px;
        max-height: 440px;
        overflow-y: auto;
        margin-bottom: 20px;
    }
    .aurora-empty-state {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 280px;
        text-align: center;
        color: #6b7280;
    }
    .aurora-empty-title { font-size: 16px; font-weight: 600; color: #9ca3af; margin-bottom: 6px; }
    .aurora-empty-sub { font-size: 13px; color: #6b7280; max-width: 320px; line-height: 1.5; }

    /* ---------- Custom chat bubbles (replaces st.chat_message) ---------- */
    .chat-bubble {
        display: flex;
        align-items: flex-start;
        gap: 10px;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 14px;
        padding: 12px 16px;
        margin-bottom: 10px;
    }
    .chat-bubble.user { background: rgba(75, 94, 252, 0.08); }
    .chat-bubble.assistant { background: rgba(255, 255, 255, 0.05); }

    .bubble-avatar {
        width: 28px;
        height: 28px;
        border-radius: 50%;
        background: white;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        font-size: 20px;
    }
    .bubble-text {
        color: #f3f4f6 !important;
        font-size: 14.5px;
        line-height: 1.55;
        padding-top: 3px;
    }

    /* ---------- Dot row ---------- */
    .dot-row { display: flex; justify-content: center; gap: 8px; margin: 18px 0; }
    .dot-row span { width: 6px; height: 6px; border-radius: 50%; opacity: 0.7; }
    .dot-row span:nth-child(1) { background: #22d3ee; }
    .dot-row span:nth-child(2) { background: #4b5efc; }
    .dot-row span:nth-child(3) { background: #a855f7; }
    .dot-row span:nth-child(4) { background: #ec4899; }
    .dot-row span:nth-child(5) { background: #f97316; }

    /* ---------- Mic button ---------- */
    @keyframes mic-pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.04); }
    }
    div:has(> iframe.stCustomComponentV1) {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        width: 92px !important;
        height: 92px !important;
        margin: 8px auto 20px auto !important;
        border-radius: 50% !important;
        background: radial-gradient(circle, #3b82f6, #6366f1 70%) !important;
        box-shadow: 0 0 40px rgba(59, 130, 246, 0.55), 0 0 80px rgba(99, 102, 241, 0.25) !important;
        animation: mic-pulse 3s ease-in-out infinite;
    }
    iframe.stCustomComponentV1 {
        width: 52px !important;
        height: 52px !important;
        border-radius: 50% !important;
        overflow: hidden !important;
        border: none !important;
        display: block !important;
    }

    /* ---------- Hidden autoplay audio ---------- */
    [data-testid="stAudio"] { display: none !important; }

    /* ---------- Sidebar / buttons ---------- */
    [data-testid="stSidebar"] { background: #0d0e1a; border-right: 1px solid rgba(255,255,255,0.06); }
    .stButton button {
        background: linear-gradient(135deg, #4b5efc, #7c3aed);
        color: white; border: none; border-radius: 10px; font-weight: 600;
    }
    .status-pill {
        display: inline-block; padding: 4px 14px; border-radius: 20px;
        background: rgba(75, 94, 252, 0.15); color: #93c5fd;
        font-size: 13px; font-weight: 500; margin-bottom: 8px;
    }
</style>
"""