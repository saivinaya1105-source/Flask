from flask import flask,render_template,
import random
app = flask(__name__)
quotes = {
    " motivation": {
    "Dream big. Do it bigger.",
    "success is aa journay not a destination.",
    "Push yourself,because no one else will.",
    }
}
@app.route("/", method={"GET","POST"})
def home():
    quote = ""
    if request.method == "POST":
        topic = request.form.get("topic")
        quote = ramdom.choice(quote.get(topic, {}))
        return 
    
if __name__=="__main__":
    

from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Quotes dictionary (use lists instead of sets for random.choice)
quotes = {
    "motivation": [
        "Dream big. Do it bigger.",
        "Success is a journey, not a destination.",
        "Push yourself, because no one else will."
    ],
    "life": [
        "Life is what happens when you're busy making other plans.",
        "Keep smiling, because life is a beautiful thing.",
        "Do not take life too seriously. You will never get out of it alive."
    ]
}

@app.route("/", methods=["GET", "POST"])
def home():
    quote = ""
    if request.method == "POST":
        topic = request.form.get("topic")
        if topic in quotes:
            quote = random.choice(quotes[topic])
        else:
            quote = "No quotes available for this topic."
    return render_template("index.html", quote=quote)

if __name__ == "__main__":
    app.run(debug=True)