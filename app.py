
from flask import Flask, render_template, request, session, redirect, url_for
from textblob import TextBlob
from collections import Counter

app = Flask(__name__)

app.secret_key = "sentiment-analysis-secret-key"


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    user_text = ""

    history = session.get("history", [])

    # Analyze user-entered text
    if request.method == "POST":

        user_text = request.form.get("text", "").strip()

        if user_text:

            analysis = TextBlob(user_text)

            polarity = round(analysis.sentiment.polarity, 2)
            subjectivity = round(analysis.sentiment.subjectivity, 2)

            # Classify sentiment
            if polarity > 0.05:
                sentiment = "Positive"

            elif polarity < -0.05:
                sentiment = "Negative"

            else:
                sentiment = "Neutral"

            result = {
                "text": user_text,
                "sentiment": sentiment,
                "polarity": polarity,
                "subjectivity": subjectivity
            }

            # Store analysis history
            history.append(result)

            # Keep only the latest 20 analyses
            history = history[-20:]

            session["history"] = history

    # Calculate sentiment distribution
    counts = Counter(item["sentiment"] for item in history)

    total = len(history)

    distribution = {
        "Positive": round(counts["Positive"] / total * 100, 2) if total else 0,
        "Negative": round(counts["Negative"] / total * 100, 2) if total else 0,
        "Neutral": round(counts["Neutral"] / total * 100, 2) if total else 0
    }

    # Prepare chart data
    labels = [
        f"Analysis {i + 1}"
        for i in range(total)
    ]

    polarity_data = [
        item["polarity"] for item in history
    ]

    subjectivity_data = [
        item["subjectivity"] for item in history
    ]

    # Display dashboard
    return render_template(
        "index.html",
        result=result,
        user_text=user_text,
        history=history[::-1],
        total=total,
        distribution=distribution,
        labels=labels,
        polarity_data=polarity_data,
        subjectivity_data=subjectivity_data
    )


# Clear analysis history
@app.route("/clear", methods=["GET", "POST"])
def clear_history():

    session.pop("history", None)

    return redirect(url_for("home"))


if __name__ == "__main__":

    app.run(debug=True)

