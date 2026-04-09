from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "secret123"


# 📚 QUESTIONS DATA
questions = {
    "html": [
        {
            "question": "What does HTML stand for?",
            "options": [
                "HyperText Markup Language",
                "Home Tool Markup Language",
                "Hyperlinks Text Mark",
                "Hyper Tool Multi Language"
            ],
            "answer": "HyperText Markup Language"
        },
        {
            "question": "Which tag is used for headings?",
            "options": ["<p>", "<h1>", "<div>", "<span>"],
            "answer": "<h1>"
        },
        {
            "question": "Which tag is used for links?",
            "options": ["<a>", "<link>", "<href>", "<url>"],
            "answer": "<a>"
        },
        {
            "question": "Which tag is used for images?",
            "options": ["<img>", "<image>", "<src>", "<pic>"],
            "answer": "<img>"
        },
        {
            "question": "HTML file extension?",
            "options": [".html", ".css", ".js", ".py"],
            "answer": ".html"
        }
    ],

    "js": [
        {
            "question": "Which keyword is used to declare variable?",
            "options": ["var", "int", "string", "let var"],
            "answer": "var"
        },
        {
            "question": "Which method prints output?",
            "options": ["console.log()", "print()", "echo()", "log()"],
            "answer": "console.log()"
        },
        {
            "question": "JavaScript is?",
            "options": ["Programming Language", "Styling", "Database", "Browser"],
            "answer": "Programming Language"
        },
        {
            "question": "Which symbol is used for comments?",
            "options": ["//", "#", "<!-- -->", "**"],
            "answer": "//"
        },
        {
            "question": "Which is an array?",
            "options": ["[]", "{}", "()", "<>"],
            "answer": "[]"
        }
    ],

    "python": [
        {
            "question": "Python is?",
            "options": ["Language", "Game", "App", "Browser"],
            "answer": "Language"
        },
        {
            "question": "Print function?",
            "options": ["print()", "echo()", "log()", "write()"],
            "answer": "print()"
        },
        {
            "question": "List symbol?",
            "options": ["[]", "{}", "()", "<>"],
            "answer": "[]"
        },
        {
            "question": "Comment symbol?",
            "options": ["#", "//", "<!--", "**"],
            "answer": "#"
        },
        {
            "question": "Python file extension?",
            "options": [".py", ".js", ".html", ".css"],
            "answer": ".py"
        }
    ]
}


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/topic/<name>')
def topic(name):
    return render_template('topic.html', topic=name)


@app.route('/quiz/<name>', methods=['GET', 'POST'])
def quiz(name):
    topic_questions = questions.get(name, [])

    if not topic_questions:
        return "No questions found"

    # Reset when new quiz starts
    if 'question_index' not in session or session.get('topic') != name:
        session['question_index'] = 0
        session['score'] = 0
        session['topic'] = name

    question_index = session['question_index']

    if request.method == 'POST':
        selected = request.form.get('answer')
        correct = topic_questions[question_index]['answer']

        if selected == correct:
            session['score'] += 1

        session['question_index'] += 1
        question_index = session['question_index']

    # Quiz finished
    if question_index >= len(topic_questions):
        score = session['score']
        total = len(topic_questions)
        session.clear()
        return render_template('result.html', score=score, total=total)

    current_question = topic_questions[question_index]

    return render_template(
        'quiz.html',
        question=current_question,
        qno=question_index + 1,
        total=len(topic_questions)
    )


if __name__ == '__main__':
    app.run(debug=True)