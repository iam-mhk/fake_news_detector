from flask import Flask, request, render_template
import joblib
import re
import nltk
from nltk.corpus import stopwords

# Initialize Flask app
app = Flask(__name__)

# Load model and vectorizer
model = joblib.load('model/sklearn_model.pkl')
vectorizer = joblib.load('model/tfidf_vectorizer.pkl')

# Download stopwords if not already present
nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

# Text cleaning function
def clean_text(text):
    if not text:
        return ""
    text = re.sub(r'[^\w\s]', '', text.lower())
    tokens = text.split()
    tokens = [word for word in tokens if word not in stop_words]
    return ' '.join(tokens)

# Route for homepage
@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    if request.method == 'POST':
        news = request.form.get('news_text', '').strip()
        if news:
            cleaned = clean_text(news)
            vec = vectorizer.transform([cleaned])
            result = model.predict(vec)[0]
            prediction = "Fake News" if result == 1 else "Real News"
        else:
            prediction = "Please enter some news text to analyze."
    return render_template('index.html', prediction=prediction)

# Run the app
if __name__ == '__main__':
    print("🚀 Flask app is running at http://127.0.0.1:5000/")
    app.run(debug=True)
