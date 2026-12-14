# AI Chatbot 🤖

A simple AI-powered chatbot built using **Python, Streamlit, and FastAPI**. It accepts user queries and generates AI responses in a structured **dictionary format** using the Groq API.

## 🚀 Features

- Interactive chatbot interface using Streamlit.
- FastAPI backend for handling chat requests.
- AI-generated responses using Groq API.
- Responses returned in dictionary format.
- Simple and easy-to-use interface.

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Backend:** FastAPI
- **AI Integration:** Groq API

## 📂 Project Structure

```text
AI_Chatbot/
│
├── main.py
├── app.py
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/navyaavidi8305-star/AI_Chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd AI_Chatbot
```

### 3. Install Dependencies

```bash
pip install streamlit fastapi uvicorn groq python-dotenv requests
```

### 4. Configure Environment Variables

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

### 5. Run the FastAPI Backend

```bash
uvicorn main:app --reload
```

### 6. Run the Streamlit Frontend

Open another terminal and execute:

```bash
streamlit run app.py
```

## 💡 How It Works

1. The user enters a message through the Streamlit interface.
2. Streamlit sends the request to the FastAPI backend.
3. FastAPI processes the request and communicates with the Groq API.
4. The AI generates a response.
5. The response is returned in dictionary format and displayed to the user.

## 🔐 Security

- API keys are stored in environment variables.
- Sensitive credentials are excluded using `.gitignore`.
- Never commit your `.env` file to GitHub.

## 👩‍💻 Author

**Developed by Avidi Venkata Narasamma**