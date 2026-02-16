from flask import Flask, render_template, request

app = Flask(__name__)

# Memoria temporal de la sesión
logs_sistema = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        user = request.form.get('usuario')
        action = request.form.get('accion')
        # Insertamos al principio para que el más nuevo salga arriba
        logs_sistema.insert(0, {"usuario": user, "accion": action})
    
    return render_template('index.html', logs=logs_sistema)

if __name__ == '__main__':
    # El debug=True permite ver los cambios en caliente
    app.run(debug=True)