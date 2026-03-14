# 🥗 Calories Advisor App

An AI-powered web application that analyzes food images and provides detailed nutritional information, calorie counts, and health recommendations using Google's Gemini Vision model.

---

## 📋 Features

- **Food Item Detection** – Automatically identifies food items from uploaded images
- **Calorie Estimation** – Provides per-item and total calorie breakdown
- **Health Evaluation** – Assesses whether the meal is healthy with a brief explanation
- **Macronutrient Breakdown** – Estimates percentages of Carbohydrates, Proteins, Fats, Fiber, and Sugars
- **Diet Recommendations** – Offers personalized health tips based on the meal

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| [Streamlit](https://streamlit.io/) | Web UI framework |
| [Google Gemini 2.0 Flash](https://ai.google.dev/) | Vision + language model for food analysis |
| [Pillow (PIL)](https://pillow.readthedocs.io/) | Image handling |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## 📁 Project Structure

```
calories-advisor-app/
│
├── app.py               # Main Streamlit application
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (not committed)
└── README.md            # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/calories-advisor-app.git
cd calories-advisor-app
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate       # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
```

> 🔑 Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 🚀 Usage

1. Launch the app using the command above.
2. Upload a food image (`.jpg`, `.jpeg`, or `.png`).
3. Click the **"Tell me about the total calories"** button.
4. View the detailed nutritional analysis in the response section.

---

## 📦 Requirements

```
streamlit
google-generativeai
python-dotenv
Pillow
```

> Install all with: `pip install -r requirements.txt`

---

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GOOGLE_API_KEY` | Your Google Gemini API key |

> ⚠️ Never commit your `.env` file. Add it to `.gitignore`.

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

- [Google Generative AI](https://ai.google.dev/) for the Gemini Vision model
- [Streamlit](https://streamlit.io/) for the easy-to-use web framework
