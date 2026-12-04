
# 🧠 SmartQuizzer
## Adaptive AI-Based Quiz Generator

SmartQuizzer is an AI-powered quiz generation application developed using Python and Streamlit. It helps students test their knowledge by generating multiple-choice questions from uploaded study materials.

## 🎯 Project Objective

The main objective of SmartQuizzer is to make learning easier and more interactive through AI-generated quizzes, difficulty-based questions, instant feedback, and performance analysis.

## 🚀 Features

- 📄 Upload study materials (PDF and TXT)
- 🤖 Generate MCQs from uploaded content using AI
- 🎚 Select difficulty levels (Easy, Medium, Hard)
- 👤 Enter user details
- ⏳ 30-minute overall quiz countdown
- ⚡ Automatic submission when the timer expires
- ✅ Multiple-choice questions
- 💡 AI-generated answer explanations
- 📊 Score calculation and performance analysis
- 🏆 Achievement badges

## 🛠 Technologies Used

- Python
- Streamlit
- OpenAI API
- PyPDF2
- python-docx
- Pandas
- Plotly
- Python-dotenv

## 📁 Project Structure

```text
SmartQuizzer/
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RoopaPavani/SmartQuizzer.git
cd SmartQuizzer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure OpenAI API Key

Create a `.env` file in the project folder and add:

```text
OPENAI_API_KEY=your_openai_api_key
```

Keep your API key private. Do not upload the `.env` file to GitHub.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

## 🎮 How to Use

1. Run the SmartQuizzer application.
2. Enter your name and email.
3. Upload your study material.
4. Select the required difficulty level.
5. Generate quiz questions.
6. Answer the questions within the overall time limit.
7. View your final score and performance analysis.

## 🔮 Future Enhancements

- Topic-wise performance analytics
- Database integration
- Personalized learning recommendations
- Advanced adaptive difficulty system

## 📄 License

This project is developed for educational and academic purposes.

## 🙌 Acknowledgements

- Streamlit Documentation
- OpenAI API
- Infosys Springboard Virtual Internship Program
