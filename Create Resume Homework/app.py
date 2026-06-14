from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    resume_data = {
        "name": "Alex Doe",
        "title": "Software Engineer",
        "skills": ["Python", "HTML", "CSS", "Flask"]
    }
    return render_template('resume.html', data=resume_data)

if __name__ == '__main__':
    app.run(debug=True)