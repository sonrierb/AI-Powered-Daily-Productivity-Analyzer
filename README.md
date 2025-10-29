# AI-Powered Daily Productivity Analyzer

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![OCR](https://img.shields.io/badge/OCR-Tesseract-green)

A Streamlit-based AI application that analyzes a user’s screen activity to estimate daily productivity.  
The system extracts text from a screenshot using OCR (Optical Character Recognition) and evaluates productivity using an AI model.

---

## 📌 Overview

This application allows users to upload a desktop screenshot (e.g., work session, browser, coding environment).  
It then:

✅ Extracts text from the image using Tesseract OCR  
✅ Analyzes the content using an LLM (Groq API)  
✅ Generates a structured productivity report including:  
- Productivity Score (0–100)  
- Productivity Classification  
- Summary of Activity  
- Reasoning Behind the Evaluation  

---

## 🚀 Features

- Upload desktop screenshots (PNG, JPG, JPEG)
- OCR-based text extraction using Tesseract
- AI-based productivity classification via Groq LLM
- Visual productivity score representation
- JSON-based structured output
- Modular code design (easy to enhance or extend)
- Fallback model support for reliability

---

## 🧠 Tech Stack

| Category | Technology |
|----------|-------------|
| Language | Python 3.12 |
| Framework | Streamlit |
| OCR Engine | Tesseract OCR |
| AI Model | Groq LLM API |
| Image Processing | OpenCV, Pillow |
| Visualization | Matplotlib |
| Env Management | python-dotenv |

---

## 📂 Folder Structure

```bash
AI-Powered-Daily-Productivity-Analyzer/
│
├── app.py                  # Streamlit UI
├── llm_analyzer.py         # LLM-based productivity evaluation
├── ocr_extractor.py        # OCR extraction logic
├── processor.py            # Image pre-processing for OCR
├── report.py               # Report generation & charts
│
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (NOT uploaded)
├── .gitignore              # Files/folders excluded from GitHub
├── README.md               # Project documentation
│
└── sample_outputs/         # Add screenshots & sample visual results
    ├── example_report.png
    └── example_visualization.png

## Installation & Setup

### 1. Clone the Repository
git clone https://github.com/your-username/AI-Powered-Daily-Productivity-Analyzer.git
cd AI-Powered-Daily-Productivity-Analyzer

### 2. Create & Activate Virtual Environment
python3.12 -m venv venv

| OS          | Command                    |
| ----------- | -------------------------- |
| Windows     | `venv\Scripts\activate`    |
| macOS/Linux | `source venv/bin/activate` |

### 3. Install Dependencies
pip install -r requirements.txt

### 4. Add Environment Variables
GROQ_API_KEY=your_groq_api_key_here

## Running the Application
streamlit run app.py

## Usage Flow
1. Launch the Streamlit app
2. Upload a desktop screenshot
3. System extracts visible text using OCR
4. LLM analyzes activity and classifies productivity
5. View score, summary, reasoning & JSON output

## Sample LLM Output (JSON)


{
"summary":"Standardization is crucial for certain machine learning algorithms to function correctly. It ensures that all features are on the same scale, which is essential for K-Means and K-Nearest-Neighbours. It also improves the performance of Gradient Descent and Artificial Neural Networks."
"classification":"Highly Productive"
"reasoning":"Standardization is highly productive because it enables the use of multiple machine learning algorithms that rely on feature scaling. It improves the accuracy and efficiency of these algorithms, making it a crucial step in the data preprocessing stage."
"score":92
}

## Sample Outputs Folder
sample_outputs/

## Troubleshooting

| Issue                  | Solution                                   |
| ---------------------- | ------------------------------------------ |
| `tesseract not found`  | Install Tesseract & add to PATH            |
| Model deprecated error | Update model name in `llm_analyzer.py`     |
| Low or no OCR text     | Use image preprocessing via `processor.py` |

## Installing Tesseract (Short Guide)
### Windows
Download & install from: https://github.com/ub-mannheim/tesseract/wiki
Add installation path to System PATH.

### macOS
brew install tesseract

### Linux (Ubuntu/Debian)
sudo apt install tesseract-ocr

## License
This project is licensed under the MIT License.
You may use, modify, and distribute it with attribution.

##Author
Muskan Bansal – Gen AI Engineer