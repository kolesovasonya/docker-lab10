from flask import Flask, render_template

# Общий шаблон монтируется в /storage, а не в стандартную папку templates.
app = Flask(__name__, template_folder='/storage')


# По условию страница должна открываться сразу по https://localhost/.
@app.route('/')
@app.route('/hello')
def hello_world():
    return render_template('index.html', source_app='app1')


if __name__ == '__main__':
    # Отладчик и автоматический перезапуск для этой проверки не нужны.
    app.run(debug=False, host='0.0.0.0', port=8080)
