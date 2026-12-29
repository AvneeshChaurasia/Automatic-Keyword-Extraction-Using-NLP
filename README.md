# 🔎 Automatic Keyword Extraction Using NLP

An NLP-based application that automatically extracts the most important keywords and keyphrases from user-provided text using **YAKE (Yet Another Keyword Extractor)** and Python.

The application allows users to enter text, customize keyword extraction settings, view ranked results, and download extracted keywords in CSV or TXT format.

## 📌 Project Overview

Automatic Keyword Extraction is a Natural Language Processing (NLP) technique used to identify important words and phrases from a given text.

This project uses the YAKE statistical algorithm to identify relevant keywords without requiring model training, labelled datasets, or deep learning models.

The application is developed using Streamlit, providing a simple and interactive interface for keyword extraction.

## ✨ Features

- **Automatic Keyword Extraction:** Extracts important keywords and keyphrases from input text.
- **Customizable Keyword Count:** Select the number of keywords to extract (5–30).
- **Phrase Length Control:** Set the maximum number of words per keyword phrase.
- **Sample Text:** Load example text to test the application.
- **Ranked Results:** Displays extracted keywords according to their relevance scores.
- **Input Statistics:** Shows the total number of extracted keywords and input word count.
- **CSV Export:** Download extracted keywords in CSV format.
- **TXT Export:** Download extracted keywords in text format.
- **Interactive Interface:** Simple and user-friendly Streamlit application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| YAKE | Keyword extraction algorithm |
| Streamlit | Web application interface |
| Pandas | Data processing and tabular results |

## ⚙️ Algorithm Used

### YAKE (Yet Another Keyword Extractor)

YAKE is an unsupervised statistical keyword extraction algorithm that identifies important keywords and phrases from text.

**How it works:**
1. Takes the input text from the user.
2. Analyzes the text using statistical features.
3. Identifies important words and keyphrases.
4. Calculates relevance scores for extracted keywords.
5. Ranks the keywords based on their scores.

**Note:** Lower YAKE scores generally indicate more relevant keywords.

## 📂 Project Structure

```text
Automatic-Keyword-Extractor/
│
├── app.py
├── keyword_extractor.py
├── requirements.txt
├── README.md
│
└── Images/
    ├── result1.png
    └── result2.png
```

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Automatic-Keyword-Extractor.git
```

### 2. Navigate to the Project Directory

```bash
cd Automatic-Keyword-Extractor
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 📸 Application Results

### Result 1 – Keyword Extraction Interface

![Keyword Extraction Result 1](Screenshots/result1.png)

### Result 2 – Extracted Keywords and Scores

![Keyword Extraction Result 2](Screenshots/result2.png)

## 📥 Export Options

The application provides two download options:

- **CSV:** Saves extracted keywords and their relevance scores in a structured spreadsheet format.
- **TXT:** Saves the ranked keywords in a simple text file.

## 🎯 Applications

- Research paper analysis
- Article summarization support
- Document analysis
- Educational notes processing
- Content analysis
- Text mining
- Information retrieval

## 🔮 Future Improvements

- Support for multiple languages.
- PDF and DOCX document uploads.
- Keyword visualization using charts and word clouds.
- Comparison of YAKE with other keyword extraction algorithms such as RAKE and TF-IDF.
- Integration with AI-based text summarization.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/AvneeshChaurasia)

---

⭐ If you find this project useful, consider giving it a star!
