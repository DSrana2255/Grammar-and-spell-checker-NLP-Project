from flask import Flask, request, render_template
from Model import SpellCheckerModule

app = Flask(__name__)
spell_checker_module = SpellCheckerModule()


# 🏠 Home Route
@app.route('/')
def index():
    return render_template('index.html')


# ✍️ TEXT INPUT ROUTE
@app.route('/spell', methods=['GET', 'POST'])
def spell():
    corrected_text = ""
    mistakes = []
    mistake_count = 0

    if request.method == 'POST':
        text = request.form.get('text', '')

        if text.strip() != "":
            corrected_text, mistakes, mistake_count = spell_checker_module.correct_text(text)

    return render_template(
        'index.html',
        corrected_text=corrected_text,
        mistakes=mistakes,
        mistake_count=mistake_count
    )


# 📄 FILE INPUT ROUTE
@app.route('/grammar', methods=['GET', 'POST'])
def grammar():
    corrected_file_text = ""
    mistakes_file = []
    mistake_count_file = 0

    if request.method == 'POST':
        file = request.files.get('file')

        if file:
            readable_file = file.read().decode('utf-8', errors='ignore')

            if readable_file.strip() != "":
                corrected_file_text, mistakes_file, mistake_count_file = spell_checker_module.correct_text(readable_file)

    return render_template(
        'index.html',
        corrected_file_text=corrected_file_text,
        mistakes=mistakes_file,
        mistake_count=mistake_count_file
    )


# ▶️ Run App
if __name__ == "__main__":
    app.run(debug=True)