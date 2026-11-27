from flask import Flask, render_template

# Общий шаблон монтируется в /storage, а не в стандартную папку templates.
app = Flask(__name__, template_folder='/storage')


# По условию страница должна открываться сразу по https://localhost/.
@app.route('/')
@app.route('/hello')
def hello_world():
    # По имени приложения в ответе можно проверить балансировку.
    return render_template('index.html', source_app='app2')


if __name__ == '__main__':
    # Оба приложения слушают 8080, как указано в upstream nginx; debug выключен.
    app.run(debug=False, host='0.0.0.0', port=8080)
