# Sentiment Analysis Web Application

A web-based **Sentiment Analysis Application** developed using Python and Flask. The application analyzes user-provided text using the TextBlob library and identifies its sentiment as Positive, Negative, or Neutral.

## Project Overview

This project provides an interactive dashboard where users can enter text and analyze its emotional tone. It also displays sentiment scores and visual analytics to make the results easier to understand.

## Features

- **Sentiment Classification:** Identifies Positive, Negative, and Neutral sentiments.
- **Polarity Score:** Measures the positivity or negativity of the input text.
- **Subjectivity Score:** Determines whether the text expresses personal opinions or factual information.
- **Interactive Dashboard:** Displays sentiment analysis results in a structured dashboard.
- **Sentiment Distribution:** Visualizes the distribution of sentiment categories.
- **Analysis History:** Maintains a record of recent text analyses.
- **Clear History:** Allows users to clear their analysis history.

## Technologies Used

- Python
- Flask
- TextBlob
- HTML5
- CSS3
- JavaScript
- Chart.js

## Project Structure

```text
Sentiment_Analysis_App/
│
├── app.py
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/Ameynaik2005/Sentiment-Analysis-Web-Application.git
```

**2. Navigate to the project folder**

```bash
cd Sentiment-Analysis-Web-Application
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Flask application**

```bash
python app.py
```

**5. Open the application**

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## How It Works

1. Enter a sentence or paragraph in the text input area.
2. Click the **Analyze Sentiment** button.
3. The TextBlob library calculates polarity and subjectivity.
4. The application classifies the sentiment as Positive, Negative, or Neutral.
5. The dashboard displays the results and updates the visual analytics.

## Sentiment Classification

| Polarity Score | Sentiment |
|---|---|
| Greater than 0.05 | Positive |
| Less than -0.05 | Negative |
| Between -0.05 and 0.05 | Neutral |

## Sample Input

**Positive:**
```text
I absolutely love this product. It is amazing and excellent!
```

**Negative:**
```text
I hate this product. It is terrible and disappointing!
```

**Neutral:**
```text
The meeting is scheduled for 10 AM tomorrow.
```

## Project Information

- **Project:** Sentiment Analysis Web Application
- **Task:** Task 2
- **Domain:** Python Development
- **Type:** Web Application

## Author

**Amey Naik**

GitHub: [@Ameynaik2005](https://github.com/Ameynaik2005)

---

*Developed as part of Python development internship project work.*
