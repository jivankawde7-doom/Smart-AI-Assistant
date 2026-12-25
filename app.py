
import streamlit as st
from email.utils import parseaddr

from services.email_ai import (
    summarize_email,
    analyze_email,
    generate_reply
)

from services.gmail_services import (
    fetch_recent_emails,
    save_reply_as_draft,
    send_reply
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SmartMail AI | Intelligent Email Assistant",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: #F5F7FB;
    }

    [data-testid="stSidebar"] {
        background: #142238;
    }

    [data-testid="stSidebar"] * {
        color: #E8EEF8;
    }

    [data-testid="stSidebar"] .stRadio label {
        color: #E8EEF8;
    }

    .brand {
        font-size: 25px;
        font-weight: 800;
        color: white;
        letter-spacing: -1px;
        margin-bottom: 2px;
    }

    .brand-subtitle {
        color: #A7B7CE;
        font-size: 12px;
        margin-bottom: 25px;
    }

    .main-header {
        font-size: 30px;
        font-weight: 800;
        color: #17243B;
        letter-spacing: -1px;
        margin-bottom: 3px;
    }

    .main-subtitle {
        color: #77849A;
        font-size: 14px;
        margin-bottom: 22px;
    }

    .section-heading {
        font-size: 19px;
        font-weight: 700;
        color: #17243B;
        margin-top: 12px;
        margin-bottom: 12px;
    }

    .metric-card {
        background: white;
        padding: 20px;
        border: 1px solid #E8ECF3;
        border-radius: 14px;
        min-height: 115px;
    }

    .metric-label {
        color: #77849A;
        font-size: 13px;
        font-weight: 500;
    }

    .metric-value {
        color: #17243B;
        font-size: 29px;
        font-weight: 800;
        margin-top: 8px;
    }

    .metric-icon {
        font-size: 20px;
    }

    .info-card {
        background: white;
        border: 1px solid #E8ECF3;
        border-radius: 14px;
        padding: 20px;
    }

    .muted {
        color: #77849A;
        font-size: 13px;
    }

    .stButton > button {
        border-radius: 9px;
        font-weight: 600;
        min-height: 42px;
    }

    div[data-testid="stTextArea"] textarea {
        border-radius: 10px;
        border: 1px solid #DCE3ED;
    }

    div[data-testid="stTextInput"] input {
        border-radius: 9px;
    }

    div[data-testid="stSelectbox"] > div {
        border-radius: 9px;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #E8ECF3;
        padding: 15px;
        border-radius: 12px;
    }

    hr {
        border-color: #E8ECF3;
    }

            /* Fix text visibility on light backgrounds */
        .stApp {
            background-color: #f8fafc;
            color: #1e293b;
        }

        .main .block-container {
            color: #1e293b;
        }

        .stMarkdown,
        .stMarkdown p,
        .stMarkdown span,
        .stMarkdown label,
        .stText,
        .stCaption {
            color: #1e293b;
        }

        /* Input fields */
        .stTextInput input,
        .stTextArea textarea,
        .stSelectbox div[data-baseweb="select"] {
            background-color: #ffffff;
            color: #1e293b;
        }

        /* Selectbox text */
        .stSelectbox div,
        .stSelectbox span {
            color: #1e293b;
        }

        /* Tabs */
        .stTabs [data-baseweb="tab"] {
            color: #334155;
        }

        /* Headings */
        h1, h2, h3, h4, h5, h6 {
            color: #0f172a !important;
        }

        /* Labels */
        .stTextInput label,
        .stTextArea label,
        .stSelectbox label {
            color: #334155 !important;
        }

        /* ===== INBOX & AI ASSISTANT COLOR FIX ===== */



/* ===== SMARTMAIL INBOX CONTRAST FIX ===== */

/* Success, warning and info messages */
[data-testid="stAlert"] {
    background-color: #eff6ff !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: #1e3a8a !important;
}

/* Success notification */
[data-testid="stAlert"][kind="success"] {
    background-color: #ffffff !important;
    border-color: #86efac !important;
}

[data-testid="stAlert"][kind="success"] p,
[data-testid="stAlert"][kind="success"] span {
    color: #166534 !important;
}

/* Email dropdown */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] * {
    color: #1e293b !important;
}

/* Dropdown options */
[data-baseweb="popover"] [role="option"] {
    background-color: #ffffff !important;
    color: #1e293b !important;
}

[data-baseweb="popover"] [role="option"]:hover {
    background-color: #e2e8f0 !important;
}

/* All regular buttons */
.stButton > button {
    background-color: #1e40af !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
}

.stButton > button:hover {
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #e2e8f0 !important;
}

/* Sidebar navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #e2e8f0 !important;
}

/* Email and AI section headings */
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: #0f172a !important;
}

/* Fix Gmail connection message in sidebar */
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #ffffff !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] span,
[data-testid="stSidebar"] [data-testid="stAlert"] div {
    color: #000000 !important;
}

/* Also fix sidebar status text */
[data-testid="stSidebar"] [data-testid="stInfo"] {
    color: #000000 !important;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "gmail_emails": [],
    "notification": None,
    "sent_message_id": None,
    "selected_gmail_email": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def metric_card(icon, label, value):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
    """, unsafe_allow_html=True)


def fetch_emails():
    try:
        with st.spinner("Connecting to Gmail..."):
            emails = fetch_recent_emails(10)

        st.session_state["gmail_emails"] = emails
        st.session_state["notification"] = (
            "success",
            f"Successfully fetched {len(emails)} emails!"
        )

    except Exception as e:
        st.session_state["notification"] = (
            "error",
            f"Gmail connection failed: {e}"
        )


def show_notification():
    notification = st.session_state.get("notification")

    if notification:
        notification_type, message = notification

        if notification_type == "success":
            st.success(message)
        elif notification_type == "error":
            st.error(message)
        elif notification_type == "info":
            st.info(message)

        if notification_type == "success" and st.session_state.get("sent_message_id"):
            st.caption(
                f"Gmail Message ID: {st.session_state['sent_message_id']}"
            )

        if st.button("Dismiss notification", key="dismiss_notification"):
            st.session_state["notification"] = None
            st.session_state["sent_message_id"] = None
            st.rerun()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
        <div class="brand">📧 SmartMail AI</div>
        <div class="brand-subtitle">
            INTELLIGENT EMAIL WORKSPACE
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("##### WORKSPACE")

    page = st.radio(
        "Navigation",
        ["Dashboard", "Inbox & AI Assistant"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("##### GMAIL CONNECTION")

    if st.session_state["gmail_emails"]:
        st.success("Gmail data loaded")
    else:
        st.info("Fetch your inbox to begin")

    if st.button("↻ Fetch Recent Emails", use_container_width=True):
        fetch_emails()
        st.rerun()

    st.markdown("---")

    st.markdown("""
        <div style="color:#A7B7CE; font-size:12px;">
            POWERED BY<br>
            <b>LangChain + Google Gemini</b><br><br>
            SmartMail AI v1.0
        </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-header">SmartMail AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">'
    'Your intelligent workspace for managing emails with AI.'
    '</div>',
    unsafe_allow_html=True
)

show_notification()

emails = st.session_state["gmail_emails"]


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="section-heading">Workspace Overview</div>',
        unsafe_allow_html=True
    )

    total_emails = len(emails)

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("📩", "Emails Loaded", total_emails)

    with col2:
        metric_card("🤖", "AI Tools Available", "03")

    with col3:
        metric_card("⚡", "Email Assistant", "Active")

    st.write("")

    left, right = st.columns([1.5, 1])

    with left:
        with st.container(border=True):
            st.markdown("### Welcome to SmartMail AI")
            st.write(
                "Manage your Gmail inbox, understand emails faster, "
                "and create professional replies with artificial intelligence."
            )

            st.markdown("**Your available tools**")

            st.markdown("""
            - ✨ AI-powered email summarization
            - 🔍 Email classification and priority analysis
            - ✉️ Context-aware reply generation
            - 💾 Save replies directly to Gmail Drafts
            - 📤 Send emails with explicit confirmation
            """)

            if st.button(
                "Open Inbox & AI Assistant",
                type="primary",
                use_container_width=True
            ):
                st.session_state["dashboard_navigation"] = True
                st.rerun()

    with right:
        with st.container(border=True):
            st.markdown("### Quick Start")

            st.write("**1. Connect your inbox**")
            st.caption("Fetch your recent Gmail messages.")

            st.write("**2. Select an email**")
            st.caption("Choose a message to work with.")

            st.write("**3. Use AI assistance**")
            st.caption("Summarize, analyze or generate a reply.")

            st.write("**4. Take action**")
            st.caption("Save a draft or send after confirmation.")

    if emails:
        st.markdown(
            '<div class="section-heading">Recently Loaded Emails</div>',
            unsafe_allow_html=True
        )

        for email in emails[:5]:
            with st.container(border=True):
                st.markdown(f"**{email['subject']}**")
                st.caption(
                    f"{email['sender']}  •  {email['date']}"
                )
                st.write(email.get("snippet", "")[:180])

    else:
        st.info(
            "Your inbox is not loaded yet. "
            "Use Fetch Recent Emails in the sidebar to get started."
        )


# --------------------------------------------------
# INBOX AND AI ASSISTANT PAGE
# --------------------------------------------------

elif page == "Inbox & AI Assistant":

    st.markdown(
        '<div class="section-heading">📩 Your Gmail Inbox</div>',
        unsafe_allow_html=True
    )

    if not emails:

        st.info(
        "No emails loaded. Click Fetch Recent Emails in the sidebar."
    )

        if st.button("Fetch Gmail Inbox", type="primary"):
            fetch_emails()
            st.rerun()

        st.stop()

    else:

        st.caption(f"{len(emails)} emails loaded from your Gmail inbox.")

        selected_email = st.selectbox(
            "Select an email",
            emails,
            format_func=lambda email:
                f"{email['subject']} | {email['sender']}",
            key="selected_gmail_email",
            label_visibility="collapsed"
        )

        if selected_email is None:
            st.warning("Please select an email.")
            st.stop()

        email_id = selected_email["id"]

        # Unique keys for every email
        summary_key = f"summary_{email_id}"
        analysis_key = f"analysis_{email_id}"
        reply_key = f"gmail_reply_editor_{email_id}"
        confirm_key = f"confirm_send_{email_id}"

        # Reset send confirmation after successful send
        if st.session_state.pop(f"reset_{confirm_key}", False):
            st.session_state[confirm_key] = False

        st.write("")

        # EMAIL PREVIEW
        with st.container(border=True):

            st.markdown("### ✉️ Email Details")

            st.markdown(f"**Subject:** {selected_email['subject']}")
            st.markdown(f"**From:** {selected_email['sender']}")
            st.markdown(f"**Date:** {selected_email['date']}")

            st.divider()

            st.markdown("**Email Message**")

            st.text_area(
                "Email content",
                value=selected_email["body"],
                height=200,
                disabled=True,
                key=f"email_body_{email_id}",
                label_visibility="collapsed"
            )

        # AI SUMMARY AND ANALYSIS
        st.markdown(
            '<div class="section-heading">🤖 AI Email Intelligence</div>',
            unsafe_allow_html=True
        )

        summary_tab, analysis_tab = st.tabs([
            "✨ Email Summary",
            "🔍 Email Analysis"
        ])

        with summary_tab:

            if st.button(
                "Generate AI Summary",
                type="primary",
                key=f"summarize_{email_id}"
            ):
                try:
                    with st.spinner("Gemini is summarizing your email..."):
                        result = summarize_email(selected_email["body"])

                    st.session_state[summary_key] = result

                except Exception as e:
                    st.error(f"Summary generation failed: {e}")

            if summary_key in st.session_state:
                with st.container(border=True):
                    st.markdown("### Email Summary")
                    st.write(st.session_state[summary_key])

        with analysis_tab:

            if st.button(
                "Analyze This Email",
                type="primary",
                key=f"analyze_{email_id}"
            ):
                try:
                    with st.spinner("Analyzing email..."):
                        result = analyze_email(selected_email["body"])

                    st.session_state[analysis_key] = result

                except Exception as e:
                    st.error(f"Email analysis failed: {e}")

            if analysis_key in st.session_state:

                result = st.session_state[analysis_key]

                with st.container(border=True):

                    st.markdown("### Analysis Results")

                    a, b, c = st.columns(3)

                    a.metric("Category", result.category)
                    b.metric("Priority", result.priority)
                    c.metric("Sentiment", result.sentiment)

                    st.markdown("**Sender's Intent**")
                    st.write(result.intent)

                    st.markdown("**Deadline**")
                    st.write(result.deadline)

                    st.markdown("**Key Points**")
                    for point in result.key_points:
                        st.markdown(f"- {point}")

                    st.markdown("**Action Items**")
                    if result.action_items:
                        for task in result.action_items:
                            st.markdown(f"- {task}")
                    else:
                        st.caption("No action items identified.")

        # SMART REPLY
        st.markdown("---")

        st.markdown(
            '<div class="section-heading">✉️ Smart Reply Studio</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Generate a contextual reply, edit it, and save or send it."
        )

        reply_instructions = st.text_input(
            "How should AI respond?",
            placeholder="Example: Reply professionally and confirm my availability.",
            key=f"reply_instructions_{email_id}"
        )

        if st.button(
            "✨ Generate Smart Reply",
            type="primary",
            key=f"generate_{email_id}"
        ):

            try:
                with st.spinner("Gemini is writing your reply..."):

                    reply = generate_reply(
                        selected_email["body"],
                        reply_instructions
                    )

                st.session_state[reply_key] = reply
                st.session_state.pop(f"sent_{email_id}", None)

                # Reset confirmation before rendering the checkbox
                st.session_state[f"reset_{confirm_key}"] = True
                st.rerun()

            except Exception as e:
                st.error(f"Reply generation failed: {e}")

        # DISPLAY REPLY EDITOR
        if reply_key in st.session_state:

            with st.container(border=True):

                st.markdown("### 📝 Edit Your Reply")

                edited_reply = st.text_area(
                    "Your reply",
                    height=230,
                    key=reply_key,
                    label_visibility="collapsed"
                )

                sender_name, sender_email = parseaddr(
                    selected_email["sender"]
                )

                reply_subject = selected_email["subject"]

                if not reply_subject.lower().startswith("re:"):
                    reply_subject = f"Re: {reply_subject}"

                # SAVE DRAFT
                st.markdown("#### 💾 Save to Gmail Drafts")

                if st.button(
                    "Save as Gmail Draft",
                    key=f"save_draft_{email_id}",
                    use_container_width=True
                ):

                    try:
                        if not sender_email or "@" not in sender_email:
                            st.error("Invalid recipient email address.")

                        elif not edited_reply.strip():
                            st.error("Reply cannot be empty.")

                        else:
                            with st.spinner("Saving Gmail draft..."):

                                draft = save_reply_as_draft(
                                    to_email=sender_email,
                                    subject=selected_email["subject"],
                                    reply_body=edited_reply,
                                    thread_id=selected_email.get("thread_id")
                                )

                            st.success("Draft saved successfully!")

                    except Exception as e:
                        st.error(f"Draft creation failed: {e}")

                st.divider()

                # SEND EMAIL
                st.markdown("#### 📤 Send Email")

                st.markdown(f"**Recipient:** {sender_email or 'Invalid recipient'}")
                st.markdown(f"**Subject:** {reply_subject}")

                st.info(
                    "Review your recipient, subject and reply before sending."
                )

                if st.session_state.get(f"sent_{email_id}"):
                    st.success("This reply has already been sent.")

                else:

                    confirm_send = st.checkbox(
                        "I have reviewed this email and confirm sending.",
                        key=confirm_key
                    )

                    if st.button(
                        "🚀 Confirm & Send Email",
                        type="primary",
                        disabled=(
                            not confirm_send
                            or not sender_email
                            or not edited_reply.strip()
                        ),
                        key=f"send_email_{email_id}",
                        use_container_width=True
                    ):

                        try:
                            with st.spinner("Sending email through Gmail..."):

                                sent_message = send_reply(
                                    to_email=sender_email,
                                    subject=selected_email["subject"],
                                    reply_body=edited_reply,
                                    thread_id=selected_email.get("thread_id")
                                )

                            st.session_state[f"sent_{email_id}"] = True
                            st.session_state["notification"] = (
                                "success",
                                "Your email was sent successfully!"
                            )
                            st.session_state["sent_message_id"] = (
                                sent_message["id"]
                            )

                            # Reset confirmation on the next rerun
                            st.session_state[f"reset_{confirm_key}"] = True

                            st.rerun()

                        except Exception as e:
                            st.error(f"Email sending failed: {e}")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#8995A8; font-size:12px;">
        SmartMail AI © 2026 · Powered by LangChain and Google Gemini
        <br>
        Intelligent email management, simplified.
    </div>
    """,
    unsafe_allow_html=True
)
