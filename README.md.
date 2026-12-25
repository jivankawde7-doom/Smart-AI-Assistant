# SmartMail AI 📧

**An AI-powered Gmail assistant that makes email management smarter, faster, and easier.**

SmartMail AI uses Google Gemini and LangChain to understand emails, extract important information, classify messages, and generate intelligent replies.

## ✨ Features

- **Gmail Integration:** Connect to your Gmail inbox using Google OAuth.
- **AI Email Summarization:** Generate concise summaries of lengthy emails.
- **Smart Email Analysis:** Automatically identify category, priority, intent, deadlines, and action items.
- **Intelligent Reply Generation:** Generate professional, context-aware email replies.
- **Gmail Draft Management:** Save AI-generated replies directly to Gmail drafts.
- **Send Emails:** Review and send replies with explicit confirmation.
- **Interactive Dashboard:** Manage emails through a Streamlit interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive user interface |
| LangChain | LLM orchestration |
| Google Gemini 2.5 Flash | AI-powered email processing |
| Gmail API | Email integration |
| Pydantic | Structured AI output |
| BeautifulSoup | HTML email parsing |

## 🏗️ Project Structure

```text
SmartMail-AI/
├── app.py
├── gmail_auth.py
├── requirements.txt
├── services/
│   ├── llm.py
│   ├── email_ai.py
│   └── gmail_services.py
├── prompts/
│   └── email_prompts.py
├── schemas/
│   └── email_schema.py
├── utils/
│   └── validators.py
└── .streamlit/
    └── config.toml
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jivankawde7-doom/Smart-AI-Assistant.git
cd Smart-AI-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

### 5. Configure Gmail API

- Create a project in Google Cloud Console.
- Enable the Gmail API.
- Configure OAuth consent screen and add your Google account as a test user if the app is in testing mode.
- Download OAuth credentials as `credentials.json`.
- Place the file in the project root.
- Run the Gmail authentication flow when launching the application.

### 6. Run the application

```bash
streamlit run app.py
```

## 🔐 Security

- API keys are stored in environment variables.
- OAuth credentials and access tokens are excluded from Git.
- Email sending requires explicit user confirmation.

**Never upload `.env`, `credentials.json`, or `token.json` to GitHub.**

## 🚀 Future Improvements

- Email attachment summarization.
- Advanced inbox search.
- Automatic email prioritization.
- Follow-up reminders.
- Multi-language email support.

## 👨‍💻 Developer

**Jivan Kawde**

GitHub: [@jivankawde7-doom](https://github.com/jivankawde7-doom)

---

*Built with Python, LangChain, Google Gemini, and Streamlit.*
