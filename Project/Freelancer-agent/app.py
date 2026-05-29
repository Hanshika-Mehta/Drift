import streamlit as st
from datetime import datetime
import os
import sys
import json

# ── Working directory (must be before agent imports) ──────────────────────────
os.chdir(os.path.dirname(os.path.abspath(__file__)))
if os.path.dirname(os.path.abspath(__file__)) not in sys.path:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.orchestrator import (
    handle_message,
    RESP_TEXT, RESP_INVOICE, RESP_PROPOSAL, RESP_REMINDER, RESP_QUERY,
)

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Drift — Work without friction",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main App Background */
    .stApp {
        background: #F8FAFC;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: #FFFFFF;
        padding: 0 !important;
        box-shadow: 2px 0 12px rgba(0, 0, 0, 0.04);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        padding: 0 !important;
        margin-top: 0 !important;
    }
    
    section[data-testid="stSidebar"] > div {
        padding-top: 0 !important;
        margin-top: 0 !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
        padding-top: 0 !important;
        gap: 0 !important;
    }
    
    [data-testid="stSidebarHeader"] {
        display: none !important;
        height: 0 !important;
        min-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    
    /* Sidebar Header Card */
    .sidebar-header {
        display: flex;
        align-items: center;
        gap: 16px;
        padding: 28px 24px;
        margin: 0;
        background: #FFFFFF;
        border-bottom: 1px solid #E2E8F0;
    }
    
    .sidebar-header-icon {
        width: 48px;
        height: 48px;
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 26px;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2);
    }
    
    .sidebar-header-text h3 {
        margin: 0;
        font-size: 18px;
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.3px;
    }
    
    .sidebar-header-text p {
        margin: 0;
        font-size: 14px;
        color: #64748B;
        font-weight: 500;
    }
    
    /* New Conversation Button */
    .stButton > button {
        width: auto;
        max-width: 100%;
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 12px;
        font-weight: 600;
        font-size: 13px;
        transition: all 0.3s ease;
        margin: 16px auto;
        box-shadow: 0 2px 8px rgba(37, 99, 235, 0.2);
        display: block;
        white-space: normal;
        word-wrap: break-word;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #1D4ED8 0%, #1E40AF 100%);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
        transform: translateY(-1px);
    }
    
    /* Conversations Section */
    .conversations-header {
        font-size: 11px;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin: 32px 0 16px 0;
        padding: 0 24px;
    }
    
    /* Conversation Item Card */
    .conversation-item {
        padding: 18px 20px;
        margin: 10px 16px;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.2s ease;
        background: #F8FAFC;
        border: 1px solid transparent;
    }
    
    .conversation-item:hover {
        background: #EFF6FF;
        border-color: #BFDBFE;
        transform: translateX(2px);
    }
    
    .conversation-item.active {
        background: #EFF6FF;
        border: 1px solid #3B82F6;
        box-shadow: 0 2px 8px rgba(59, 130, 246, 0.15);
    }
    
    .conversation-title {
        font-size: 15px;
        font-weight: 600;
        color: #0F172A;
        margin-bottom: 6px;
    }
    
    .conversation-preview {
        font-size: 13px;
        color: #64748B;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }
    
    .conversation-time {
        font-size: 12px;
        color: #94A3B8;
        float: right;
        font-weight: 500;
    }
    
    /* Quick Actions Cards */
    .quick-actions {
        margin: 32px 0;
        padding: 0 16px;
    }
    
    /* Data Overview Card */
    .data-overview {
        margin: 32px 16px;
        padding: 24px;
        background: #FFFFFF;
        border-radius: 14px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    
    .overview-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 0;
        border-bottom: 1px solid #F1F5F9;
    }
    
    .overview-item:last-child {
        border-bottom: none;
    }
    
    .overview-label {
        font-size: 14px;
        color: #64748B;
        font-weight: 500;
    }
    
    .overview-value {
        font-size: 16px;
        font-weight: 700;
        color: #0F172A;
    }
    
    .overview-value.red {
        color: #DC2626;
    }
    
    /* User Profile Card */
    .user-profile {
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        padding: 20px 24px;
        border-top: 1px solid #E2E8F0;
        background: #FFFFFF;
        display: flex;
        align-items: center;
        gap: 14px;
    }
    
    .user-avatar {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 700;
        font-size: 18px;
        box-shadow: 0 2px 8px rgba(37, 99, 235, 0.2);
    }
    
    .user-info {
        flex: 1;
    }
    
    .user-name {
        font-size: 15px;
        font-weight: 600;
        color: #0F172A;
        margin: 0;
    }
    
    .user-email {
        font-size: 13px;
        color: #64748B;
        margin: 0;
    }
    
    /* Main Header Card */
    .main-header {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 60%, #1E40AF 100%);
        padding: 32px 40px;
        border-bottom: none;
        margin: -1rem -1rem 0 -1rem;
        box-shadow: 0 4px 24px rgba(37, 99, 235, 0.28);
        position: relative;
        overflow: hidden;
    }

    .main-header::before {
        content: '';
        position: absolute;
        top: -40px;
        right: -40px;
        width: 200px;
        height: 200px;
        background: rgba(255, 255, 255, 0.06);
        border-radius: 50%;
        pointer-events: none;
    }

    .main-header::after {
        content: '';
        position: absolute;
        bottom: -60px;
        left: 30%;
        width: 260px;
        height: 260px;
        background: rgba(255, 255, 255, 0.04);
        border-radius: 50%;
        pointer-events: none;
    }
    
    .main-title {
        font-size: 28px;
        font-weight: 700;
        color: #FFFFFF !important;
        margin: 0 0 8px 0;
        letter-spacing: -0.5px;
        text-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    }
    
    .main-subtitle {
        font-size: 15px;
        color: rgba(255, 255, 255, 0.82);
        margin: 0;
        font-weight: 500;
    }
    
    .header-actions {
        float: right;
        display: flex;
        gap: 12px;
    }
    
    .icon-btn {
        width: 44px;
        height: 44px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.25);
        background: rgba(255, 255, 255, 0.15);
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.2s ease;
        font-size: 20px;
        backdrop-filter: blur(4px);
    }
    
    .icon-btn:hover {
        background: rgba(255, 255, 255, 0.28);
        border-color: rgba(255, 255, 255, 0.5);
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }
    
    /* Chat Container */
    .chat-container {
        max-width: 1000px;
        margin: 0 auto;
        padding: 40px 32px 140px 32px;
    }
    
    /* Message Cards */
    .message-wrapper {
        display: flex;
        margin-bottom: 28px;
        gap: 16px;
        animation: fadeIn 0.3s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .message-wrapper.user {
        flex-direction: row-reverse;
    }
    
    .message-avatar {
        width: 44px;
        height: 44px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        font-size: 22px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    .message-avatar.bot {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
    }
    
    .message-avatar.user {
        background: #EFF6FF;
        color: #2563EB;
        border: 2px solid #BFDBFE;
    }
    
    .message-content {
        max-width: 75%;
        background: #FFFFFF;
        padding: 20px 24px;
        border-radius: 18px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
        border: 1px solid #E2E8F0;
    }
    
    .message-wrapper.user .message-content {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        color: white;
        border: none;
        box-shadow: 0 4px 16px rgba(37, 99, 235, 0.25);
    }
    
    /* Bot message text — dark slate for full readability */
    .message-content .message-text {
        font-size: 15px;
        line-height: 1.8;
        margin: 0;
        color: #1E293B;
    }

    /* Force all child text elements to inherit readable dark color */
    .message-content p,
    .message-content li,
    .message-content ol,
    .message-content ul,
    .message-content span,
    .message-content strong,
    .message-content em {
        color: #1E293B !important;
    }

    /* User messages — keep everything white */
    .message-wrapper.user .message-content p,
    .message-wrapper.user .message-content li,
    .message-wrapper.user .message-content ol,
    .message-wrapper.user .message-content ul,
    .message-wrapper.user .message-content span,
    .message-wrapper.user .message-content strong,
    .message-wrapper.user .message-content em,
    .message-wrapper.user .message-text {
        color: #FFFFFF !important;
    }
    
    .message-time {
        font-size: 12px;
        color: #94A3B8;
        margin-top: 10px;
        display: flex;
        align-items: center;
        gap: 4px;
        font-weight: 500;
    }
    
    .message-wrapper.user .message-time {
        color: rgba(255, 255, 255, 0.8);
    }
    
    /* Invoice Card */
    .invoice-container {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 40px;
        margin: 28px 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        border: 1px solid #E2E8F0;
    }
    
    .invoice-header {
        text-align: center;
        margin-bottom: 40px;
        padding-bottom: 28px;
        border-bottom: 2px solid #E2E8F0;
    }
    
    .invoice-title {
        font-size: 32px;
        font-weight: 800;
        color: #2563EB;
        margin: 0;
        letter-spacing: -0.5px;
    }
    
    .invoice-details {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 32px;
        margin-bottom: 32px;
        padding: 24px;
        background: #F8FAFC;
        border-radius: 12px;
    }
    
    .invoice-section h4 {
        font-size: 11px;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        margin-bottom: 12px;
        letter-spacing: 1px;
    }
    
    .invoice-section p {
        font-size: 14px;
        color: #0F172A;
        margin: 6px 0;
        font-weight: 500;
    }
    
    .invoice-section strong {
        color: #0F172A;
        font-weight: 700;
    }
    
    .invoice-table {
        width: 100%;
        margin: 24px 0;
        border-collapse: collapse;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    
    .invoice-table thead {
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        color: white;
    }
    
    .invoice-table th {
        padding: 16px;
        text-align: left;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 0.5px;
    }
    
    .invoice-table td {
        padding: 16px;
        border-bottom: 1px solid #E2E8F0;
        font-size: 14px;
        color: #1E293B;
        font-weight: 500;
    }
    
    .invoice-table tbody tr:last-child td {
        border-bottom: none;
    }
    
    .invoice-total {
        text-align: right;
        margin-top: 24px;
        padding: 20px 24px;
        background: #F8FAFC;
        border-radius: 12px;
    }
    
    .invoice-total-row {
        display: flex;
        justify-content: flex-end;
        gap: 64px;
        margin: 10px 0;
        font-size: 15px;
        color: #1E293B;
        font-weight: 600;
    }
    
    .invoice-total-row.final {
        font-size: 20px;
        font-weight: 800;
        color: #2563EB;
        padding-top: 16px;
        margin-top: 12px;
        border-top: 2px solid #CBD5E1;
    }
    
    .invoice-actions {
        display: flex;
        gap: 12px;
        margin-top: 32px;
        flex-wrap: wrap;
    }
    
    .invoice-btn {
        padding: 12px 24px;
        border-radius: 10px;
        font-size: 14px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.2s ease;
        border: 1px solid #E2E8F0;
        background: #FFFFFF;
        display: flex;
        align-items: center;
        gap: 8px;
        color: #1E293B;
    }
    
    .invoice-btn:hover {
        background: #F8FAFC;
        border-color: #3B82F6;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }
    
    .invoice-btn.primary {
        background: linear-gradient(135deg, #DC2626 0%, #B91C1C 100%);
        color: white;
        border: none;
        box-shadow: 0 4px 12px rgba(220, 38, 38, 0.25);
    }
    
    .invoice-btn.primary:hover {
        background: linear-gradient(135deg, #B91C1C 0%, #991B1B 100%);
        box-shadow: 0 6px 16px rgba(220, 38, 38, 0.35);
    }
    
    /* Action Buttons */
    .action-buttons {
        display: flex;
        gap: 12px;
        margin-top: 16px;
        flex-wrap: wrap;
    }
    
    .action-btn {
        padding: 10px 20px;
        border-radius: 10px;
        font-size: 14px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.2s ease;
        border: 1px solid #E2E8F0;
        background: #FFFFFF;
        color: #1E293B;
    }
    
    .action-btn.primary {
        background: linear-gradient(135deg, #10B981 0%, #059669 100%);
        color: white;
        border: none;
        box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25);
    }
    
    .action-btn.primary:hover {
        background: linear-gradient(135deg, #059669 0%, #047857 100%);
        box-shadow: 0 6px 16px rgba(16, 185, 129, 0.35);
        transform: translateY(-2px);
    }
    
    .action-btn.secondary {
        background: #FFFFFF;
        color: #475569;
        border: 1px solid #CBD5E1;
    }
    
    .action-btn.secondary:hover {
        background: #F8FAFC;
        border-color: #94A3B8;
        transform: translateY(-2px);
    }
    
    /* Input Area Card */
    .input-container {
        position: fixed;
        bottom: 0;
        left: 280px;
        right: 0;
        background: #FFFFFF;
        border-top: 1px solid #E2E8F0;
        padding: 20px 32px;
        z-index: 100;
        box-shadow: 0 -2px 12px rgba(0, 0, 0, 0.04);
    }
    
    .input-wrapper {
        max-width: 1000px;
        margin: 0 auto;
        display: flex;
        gap: 12px;
        align-items: center;
    }
    
    .stTextInput > div > div > input {
        border-radius: 24px;
        border: 2px solid #E2E8F0;
        padding: 14px 24px;
        font-size: 14px;
        font-weight: 500;
        transition: all 0.2s ease;
        background: #F8FAFC;
        color: #1E293B !important;
        caret-color: #2563EB;
    }

    .stTextInput > div > div > input::placeholder {
        color: #94A3B8 !important;
        font-weight: 400;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #3B82F6;
        background: #FFFFFF;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.12);
        color: #1E293B !important;
        outline: none;
    }
    
    .send-button {
        width: 48px;
        height: 48px;
        border-radius: 50%;
        background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%);
        color: white;
        border: none;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.2s ease;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
    }
    
    .send-button:hover {
        background: linear-gradient(135deg, #1D4ED8 0%, #1E40AF 100%);
        transform: scale(1.08);
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.4);
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #F1F5F9;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #CBD5E1;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #94A3B8;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .input-container {
            left: 0;
            padding: 16px;
        }
        
        .main-header {
            padding: 20px 16px;
        }
        
        .chat-container {
            padding: 24px 16px 120px 16px;
        }
        
        .message-content {
            max-width: 85%;
        }
        
        .invoice-details {
            grid-template-columns: 1fr;
            gap: 20px;
        }
        
        .invoice-container {
            padding: 24px 16px;
        }
    }
</style>
""", unsafe_allow_html=True)

# ── Initialize Session State ─────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Hey! I'm Flow, your Drift assistant. I can create invoices, chase payments, write proposals, and answer any question about your business. What shall we do?",
            "timestamp": datetime.now().strftime("%I:%M %p"),
            "resp_type": RESP_TEXT,
            "data": {},
        }
    ]

if "conversations" not in st.session_state:
    st.session_state.conversations = [
        {"title": "Invoice for Acme Corp", "preview": "You: Create an invoice for Acme...", "time": "10:30 AM", "active": True},
        {"title": "Proposal for Website Project", "preview": "You: I need a proposal for...", "time": "Yesterday", "active": False},
        {"title": "Payment reminder - Beta Ltd", "preview": "You: Send payment reminder to...", "time": "2 days ago", "active": False},
        {"title": "Show unpaid invoices", "preview": "You: Show me all unpaid invoices", "time": "3 days ago", "active": False},
        {"title": "New client brief", "preview": "You: I have a new project...", "time": "3 days ago", "active": False},
    ]

# input_key is incremented after every send to force the text box to reset
if "input_key" not in st.session_state:
    st.session_state.input_key = 0
# last_processed_key tracks which input_key was already handled — prevents double-fire
if "last_processed_key" not in st.session_state:
    st.session_state.last_processed_key = -1
# pending_proposal stores a generated proposal so it always shows even if message loop fails
if "pending_proposal" not in st.session_state:
    st.session_state.pending_proposal = None

# ── Agent state ───────────────────────────────────────────────────────────────
if "current_intent" not in st.session_state:
    st.session_state.current_intent = None
if "collected_data" not in st.session_state:
    st.session_state.collected_data = {}
if "awaiting_field" not in st.session_state:
    st.session_state.awaiting_field = None

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    # Header
    st.markdown("""
    <div class="sidebar-header">
        <div class="sidebar-header-icon">🌀</div>
        <div class="sidebar-header-text">
            <h3>Drift</h3>
            <p>Work without friction</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # New Conversation Button
    if st.button("➕ New Conversation", key="new_conv"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "👋 Hey! I'm Flow, your Drift assistant. What shall we do?",
                "timestamp": datetime.now().strftime("%I:%M %p"),
                "resp_type": RESP_TEXT,
                "data": {},
            }
        ]
        st.session_state.current_intent = None
        st.session_state.collected_data = {}
        st.session_state.awaiting_field = None
        st.rerun()

    # Conversations List
    st.markdown('<div class="conversations-header">Conversations</div>', unsafe_allow_html=True)

    
    for idx, conv in enumerate(st.session_state.conversations):
        active_class = "active" if conv["active"] else ""
        st.markdown(f"""
        <div class="conversation-item {active_class}">
            <div style="display: flex; justify-content: space-between; align-items: start;">
                <div style="flex: 1;">
                    <div class="conversation-title">📄 {conv['title']}</div>
                    <div class="conversation-preview">{conv['preview']}</div>
                </div>
                <div class="conversation-time">{conv['time']}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div style="text-align: center; margin: 1rem 0;"><a href="#" style="font-size: 13px; color: #6366f1; text-decoration: none;">View all conversations</a></div>', unsafe_allow_html=True)
    
    # Quick Actions
    st.markdown('<div class="conversations-header">Quick Actions</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📝 Create Proposal", key="create_proposal", use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": "Help me create a proposal for a new client",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.session_state.messages.append({
                "role": "assistant",
                "content": "I'll help you create a professional proposal. Please provide:\n\n1. Client name\n2. Project description\n3. Estimated timeline\n4. Budget range",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.rerun()
    
    with col2:
        if st.button("🧾 Create Invoice", key="create_invoice", use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": "Create an invoice",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.session_state.messages.append({
                "role": "assistant",
                "content": "I'll help you create an invoice. Please provide:\n\n1. Client name\n2. Services/items\n3. Amount\n4. Due date",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.rerun()
    
    col3, col4 = st.columns(2)
    with col3:
        if st.button("🔔 Payment Reminder", key="payment_reminder", use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": "Send a payment reminder",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.session_state.messages.append({
                "role": "assistant",
                "content": "I'll help you draft a payment reminder. Which client and invoice number?",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.rerun()
    
    with col4:
        if st.button("📊 Show Unpaid Invoices", key="unpaid_invoices", use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": "Show unpaid invoices",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.session_state.messages.append({
                "role": "assistant",
                "content": "Here are your unpaid invoices:\n\n• Invoice #001 - Acme Corp - $1,200\n• Invoice #003 - Beta Ltd - $850\n• Invoice #005 - Gamma Inc - $2,100",
                "timestamp": datetime.now().strftime("%I:%M %p"),
            })
            st.rerun()
    
    # Data Overview — live stats from JSON files
    try:
        with open("data/invoices.json") as _f:
            _invoices = json.load(_f)
        _total_invoices = len(_invoices)
        _unpaid = len([i for i in _invoices if i.get("status") == "Unpaid"])
        _overdue = len([i for i in _invoices
                        if i.get("status") == "Unpaid"
                        and i.get("due_date", "9999-12-31") < datetime.now().strftime("%Y-%m-%d")])
    except Exception:
        _total_invoices = 0
        _unpaid = 0
        _overdue = 0

    try:
        with open("data/proposals.json") as _f:
            _proposals = json.load(_f)
        _total_proposals = len(_proposals)
    except Exception:
        _total_proposals = 0

    try:
        with open("data/clients.json") as _f:
            _clients = json.load(_f)
        _total_clients = len(_clients) if isinstance(_clients, list) else 0
    except Exception:
        _total_clients = 0

    st.markdown('<div class="conversations-header">Data Overview</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="data-overview">
        <div class="overview-item">
            <span class="overview-label">📊 Total Clients</span>
            <span class="overview-value">{_total_clients}</span>
        </div>
        <div class="overview-item">
            <span class="overview-label">📄 Total Invoices</span>
            <span class="overview-value">{_total_invoices}</span>
        </div>
        <div class="overview-item">
            <span class="overview-label">⚠️ Unpaid Invoices</span>
            <span class="overview-value red">{_unpaid}</span>
        </div>
        <div class="overview-item">
            <span class="overview-label">📝 Total Proposals</span>
            <span class="overview-value">{_total_proposals}</span>
        </div>
        <div class="overview-item">
            <span class="overview-label">🔔 Overdue Invoices</span>
            <span class="overview-value red">{_overdue}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # User Profile (at bottom)
    st.markdown("""
    <div class="user-profile">
        <div class="user-avatar">F</div>
        <div class="user-info">
            <p class="user-name">Freelancer</p>
            <p class="user-email">freelancer@example.com</p>
        </div>
        <div style="cursor: pointer;">⚙️</div>
    </div>
    """, unsafe_allow_html=True)

# ── Main Chat Area ───────────────────────────────────────────────────────────
# Header
st.markdown("""
<div class="main-header">
    <div class="header-actions">
        <div class="icon-btn">☀️</div>
        <div class="icon-btn">🗑️</div>
    </div>
    <h1 class="main-title">🤖 Drift </h1>
    <p class="main-subtitle">"Work without friction"</p>
</div>
""", unsafe_allow_html=True)

# Chat Messages
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"""
        <div class="message-wrapper user">
            <div class="message-avatar user">👤</div>
            <div class="message-content">
                <p class="message-text">{message['content']}</p>
                <div class="message-time">{message['timestamp']} ✓✓</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        resp_type = message.get("resp_type", RESP_TEXT)
        data = message.get("data", {})
        ts = message["timestamp"]
        content = message["content"]

        # ── Standard text bubble ──────────────────────────────────────────────
        st.markdown(f"""
        <div class="message-wrapper">
            <div class="message-avatar bot">🤖</div>
            <div class="message-content" style="max-width: 85%;">
                <p class="message-text" style="white-space: pre-wrap;">{content}</p>
                <div class="message-time">{ts}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Invoice card ──────────────────────────────────────────────────────
        if resp_type == RESP_INVOICE and data.get("invoice_data"):
            inv = data["invoice_data"]
            total = data.get("total", 0)
            st.markdown(f"""
            <div class="invoice-container">
                <div class="invoice-header">
                    <h2 class="invoice-title">INVOICE</h2>
                </div>
                <div class="invoice-details">
                    <div class="invoice-section">
                        <h4>Bill To</h4>
                        <p><strong>{inv.get('client_name','')}</strong></p>
                    </div>
                    <div class="invoice-section" style="text-align:right;">
                        <p><strong>Due Date:</strong> {inv.get('due_date','')}</p>
                        <p><strong>Payment:</strong> {inv.get('payment_details','')}</p>
                    </div>
                </div>
                <table class="invoice-table">
                    <thead><tr>
                        <th>Project</th>
                        <th style="text-align:center;">Hours</th>
                        <th style="text-align:right;">Rate</th>
                        <th style="text-align:right;">Amount</th>
                    </tr></thead>
                    <tbody><tr>
                        <td>{inv.get('project_name','')}</td>
                        <td style="text-align:center;">{inv.get('hours','')}</td>
                        <td style="text-align:right;">${float(inv.get('rate',0)):,.2f}</td>
                        <td style="text-align:right;">${total:,.2f}</td>
                    </tr></tbody>
                </table>
                <div class="invoice-total">
                    <div class="invoice-total-row final">
                        <span>Total Due</span>
                        <span>${total:,.2f}</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # ── Download invoice as DOCX ─────────────────────────────────────
            try:
                import io
                from docx import Document as _Doc
                from docx.enum.text import WD_ALIGN_PARAGRAPH

                _buf = io.BytesIO()
                _doc = _Doc()

                _heading = _doc.add_heading("INVOICE", 0)
                _heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
                _doc.add_paragraph("")

                _meta = _doc.add_table(rows=3, cols=2)
                _meta.style = "Table Grid"
                for _i, (_lbl, _val) in enumerate([
                    ("Bill To", inv.get("client_name", "")),
                    ("Due Date", inv.get("due_date", "")),
                    ("Payment Details", inv.get("payment_details", "")),
                ]):
                    _meta.cell(_i, 0).text = _lbl
                    _meta.cell(_i, 1).text = _val
                _doc.add_paragraph("")

                _tbl = _doc.add_table(rows=2, cols=4)
                _tbl.style = "Table Grid"
                for _j, _h in enumerate(["Project", "Hours", "Rate ($/hr)", "Amount ($)"]):
                    _tbl.cell(0, _j).text = _h
                _tbl.cell(1, 0).text = inv.get("project_name", "")
                _tbl.cell(1, 1).text = str(inv.get("hours", ""))
                _tbl.cell(1, 2).text = f"{float(inv.get('rate', 0)):,.2f}"
                _tbl.cell(1, 3).text = f"{total:,.2f}"
                _doc.add_paragraph("")

                _tp = _doc.add_paragraph(f"Total Due: ${total:,.2f}")
                _tp.runs[0].bold = True

                _doc.save(_buf)
                _buf.seek(0)
                _fname = f"Invoice_{inv.get('client_name','client')}_{inv.get('due_date','')}.docx"
                _dl_key = f"dl_inv_{ts.replace(' ','').replace(':','')}"
                st.download_button(
                    label="📥 Download Invoice (.docx)",
                    data=_buf.getvalue(),
                    file_name=_fname,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    key=_dl_key,
                )
            except Exception as _dl_err:
                st.warning(f"Download unavailable: {_dl_err}")


        # ── Proposal card ────────────────────────────────────────────────────
        elif resp_type == RESP_PROPOSAL and data.get("proposal_text"):
            prop         = data.get("proposal_data", {})
            _ptxt        = data["proposal_text"]
            _pkey        = ts.replace(" ", "").replace(":", "")
            _edit_key    = f"prop_edit_{_pkey}"
            _saved_key   = f"prop_saved_{_pkey}"

            if _saved_key not in st.session_state:
                st.session_state[_saved_key] = _ptxt
            if _edit_key not in st.session_state:
                st.session_state[_edit_key] = False

            _live_text = st.session_state[_saved_key]

            # ── Header ───────────────────────────────────────────────────────
            st.markdown(
                f'<div class="invoice-container" style="border-left:4px solid #10B981;">'
                f'<div class="invoice-header">'
                f'<h2 class="invoice-title" style="color:#10B981;">PROPOSAL</h2>'
                f'<p style="color:#64748B;margin-top:6px;font-size:15px;">'
                f'{prop.get("project_title","")} &mdash; <strong>{prop.get("client_name","")}</strong>'
                f'</p></div></div>',
                unsafe_allow_html=True,
            )

            # ── Body (edit mode OR read mode) ─────────────────────────────
            if st.session_state[_edit_key]:
                _new_text = st.text_area(
                    "Proposal text",
                    value=_live_text,
                    height=500,
                    key=f"prop_ta_{_pkey}",
                    label_visibility="collapsed",
                )
                _sa, _ca = st.columns(2)
                with _sa:
                    if st.button("Save", key=f"prop_sv_{_pkey}", use_container_width=True):
                        st.session_state[_saved_key] = _new_text
                        st.session_state[_edit_key]  = False
                        st.rerun()
                with _ca:
                    if st.button("Cancel", key=f"prop_cx_{_pkey}", use_container_width=True):
                        st.session_state[_edit_key] = False
                        st.rerun()
            else:
                st.markdown(_live_text)

                # ── Action buttons ────────────────────────────────────────
                _da, _ea = st.columns(2)

                with _da:
                    try:
                        import io
                        from docx import Document as _PDoc
                        _pb = io.BytesIO()
                        _pd = _PDoc()
                        _pd.add_heading("Project Proposal", 0)
                        _pd.add_heading(f"Client: {prop.get('client_name','')}", level=2)
                        _pd.add_heading(f"Project: {prop.get('project_title','')}", level=2)
                        _pd.add_paragraph("")
                        for _ln in _live_text.split("\n"):
                            if _ln.strip():
                                _pd.add_paragraph(_ln)
                        _pd.save(_pb)
                        _pb.seek(0)
                        _fn = f"Proposal_{prop.get('client_name','client')}_{prop.get('project_title','')[:20]}.docx"
                        st.download_button(
                            label="Download Proposal (.docx)",
                            data=_pb.getvalue(),
                            file_name=_fn,
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            key=f"prop_dl_{_pkey}",
                            use_container_width=True,
                        )
                    except Exception as _ex:
                        st.warning(f"Download error: {_ex}")

                with _ea:
                    if st.button("Edit Proposal", key=f"prop_eb_{_pkey}", use_container_width=True):
                        st.session_state[_edit_key] = True
                        st.rerun()


        # ── Reminder card ─────────────────────────────────────────────────────
        elif resp_type == RESP_REMINDER and data.get("sent"):
            st.markdown(f"""
            <div class="invoice-container" style="border-left:4px solid #F59E0B;">
                <div class="invoice-header">
                    <h2 class="invoice-title" style="color:#F59E0B;">📧 REMINDER SENT</h2>
                    <p style="color:#64748B;margin-top:8px;">To: {data.get('recipient','')}</p>
                </div>
                <div style="white-space:pre-wrap;font-size:14px;line-height:1.8;color:#1E293B;">{data.get('reminder_text','')}</div>
            </div>
            """, unsafe_allow_html=True)

        # ── Query / unpaid invoices ────────────────────────────────────────────
        elif resp_type == RESP_QUERY and data.get("invoices"):
            rows = ""
            for inv in data["invoices"]:
                t = float(inv.get("hours", 0)) * float(inv.get("rate", 0))
                rows += f"<tr><td>{inv.get('client_name','')}</td><td>{inv.get('project_name','')}</td><td style='text-align:right;'>${t:,.2f}</td><td>{inv.get('due_date','')}</td></tr>"
            st.markdown(f"""
            <div class="invoice-container">
                <div class="invoice-header">
                    <h2 class="invoice-title" style="color:#DC2626;">⚠️ UNPAID INVOICES</h2>
                </div>
                <table class="invoice-table">
                    <thead><tr>
                        <th>Client</th><th>Project</th>
                        <th style="text-align:right;">Amount</th>
                        <th>Due Date</th>
                    </tr></thead>
                    <tbody>{rows}</tbody>
                </table>
            </div>
            """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Add spacing for fixed input
st.markdown('<div style="height: 100px;"></div>', unsafe_allow_html=True)

# ── Input Area (Fixed at bottom) ─────────────────────────────────────────────
st.markdown('<div class="input-container">', unsafe_allow_html=True)
st.markdown('<div class="input-wrapper">', unsafe_allow_html=True)

col1, col2 = st.columns([10, 1])

with col1:
    user_input = st.text_input(
        "Type your message...",
        key=f"user_input_{st.session_state.input_key}",
        placeholder="Type your message...",
        label_visibility="collapsed"
    )

with col2:
    send_button = st.button("➤", key="send_btn", use_container_width=True)

st.markdown('</div></div>', unsafe_allow_html=True)

# ── Handle message sending ────────────────────────────────────────────────────
# Guard: only fire on an explicit send AND only if this input_key hasn't been
# processed yet. This prevents any double-fire from Streamlit reruns.
_current_key = st.session_state.input_key
if send_button and user_input and _current_key != st.session_state.last_processed_key:

    # Mark as processed immediately — before any API call — so a mid-spinner
    # rerun can never re-enter this block for the same message.
    st.session_state.last_processed_key = _current_key

    # 1. Append user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": datetime.now().strftime("%I:%M %p"),
    })

    # 2. Route through intent → agent pipeline
    with st.spinner("Flow is thinking..."):
        try:
            result = handle_message(user_input, st.session_state)
        except Exception as e:
            result = {
                "type": RESP_TEXT,
                "text": f"⚠️ Something went wrong: `{str(e)}`\n\nPlease try again.",
                "data": {},
            }

    # 3. Append assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["text"],
        "timestamp": datetime.now().strftime("%I:%M %p"),
        "resp_type": result["type"],
        "data": result.get("data", {}),
    })

    # 3b. If proposal generated, store separately for guaranteed display
    if result["type"] == RESP_PROPOSAL and result.get("data", {}).get("proposal_text"):
        st.session_state.pending_proposal = result["data"]

    # 4. Update sidebar preview
    if st.session_state.conversations:
        st.session_state.conversations[0]["preview"] = f"You: {user_input[:40]}..."
        st.session_state.conversations[0]["time"] = datetime.now().strftime("%I:%M %p")

    # 5. Increment key → clears text box; next rerun sees a fresh empty input
    st.session_state.input_key += 1
    st.rerun()

# ── Persistent Proposal Panel ─────────────────────────────────────────────────
# Displayed below the chat whenever a proposal has been generated.
# This is the guaranteed display path — independent of the message loop.
_pp = st.session_state.get("pending_proposal")
if _pp and _pp.get("proposal_text"):
    _pprop  = _pp.get("proposal_data", {})
    _pptxt  = _pp["proposal_text"]
    _ppkey  = "persistent_proposal"
    _pp_ek  = "pp_edit"
    _pp_sk  = "pp_saved"

    if _pp_sk not in st.session_state:
        st.session_state[_pp_sk] = _pptxt
    if _pp_ek not in st.session_state:
        st.session_state[_pp_ek] = False

    _pp_live = st.session_state[_pp_sk]

    st.markdown("---")
    st.markdown(
        f'<div class="invoice-container" style="border-left:4px solid #10B981;">'
        f'<div class="invoice-header">'
        f'<h2 class="invoice-title" style="color:#10B981;">PROPOSAL GENERATED</h2>'
        f'<p style="color:#64748B;margin-top:6px;font-size:15px;">'
        f'{_pprop.get("project_title","")} &mdash; <strong>{_pprop.get("client_name","")}</strong>'
        f'</p></div></div>',
        unsafe_allow_html=True,
    )

    if st.session_state[_pp_ek]:
        _pp_new = st.text_area(
            "Edit", value=_pp_live, height=500,
            key="pp_textarea", label_visibility="collapsed"
        )
        _ppc1, _ppc2 = st.columns(2)
        with _ppc1:
            if st.button("Save Changes", key="pp_save", use_container_width=True):
                st.session_state[_pp_sk] = _pp_new
                st.session_state[_pp_ek] = False
                st.rerun()
        with _ppc2:
            if st.button("Cancel", key="pp_cancel", use_container_width=True):
                st.session_state[_pp_ek] = False
                st.rerun()
    else:
        st.markdown(_pp_live)
        _ppd1, _ppd2, _ppd3 = st.columns([2, 2, 1])
        with _ppd1:
            try:
                import io
                from docx import Document as _PPDoc
                _ppbuf = io.BytesIO()
                _ppdoc = _PPDoc()
                _ppdoc.add_heading("Project Proposal", 0)
                _ppdoc.add_heading(f"Client: {_pprop.get('client_name','')}", level=2)
                _ppdoc.add_heading(f"Project: {_pprop.get('project_title','')}", level=2)
                _ppdoc.add_paragraph("")
                for _ppl in _pp_live.split("\n"):
                    if _ppl.strip():
                        _ppdoc.add_paragraph(_ppl)
                _ppdoc.save(_ppbuf)
                _ppbuf.seek(0)
                _ppfn = f"Proposal_{_pprop.get('client_name','client')}_{_pprop.get('project_title','')[:20]}.docx"
                st.download_button(
                    label="Download Proposal (.docx)",
                    data=_ppbuf.getvalue(),
                    file_name=_ppfn,
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    key="pp_download",
                    use_container_width=True,
                )
            except Exception as _ppe:
                st.warning(f"Download error: {_ppe}")
        with _ppd2:
            if st.button("Edit Proposal", key="pp_edit_btn", use_container_width=True):
                st.session_state[_pp_ek] = True
                st.rerun()
        with _ppd3:
            if st.button("Clear ✕", key="pp_dismiss", use_container_width=True):
                st.session_state.pending_proposal = None
                st.session_state.pop(_pp_sk, None)
                st.session_state.pop(_pp_ek, None)
                st.rerun()



# Made with Bob
