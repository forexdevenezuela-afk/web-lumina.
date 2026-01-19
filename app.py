# Importamos la herramienta Flask para crear sitios web
from flask import Flask, render_template

# Creamos la aplicación
app = Flask(__name__)

# Le decimos a Python qué mostrar cuando alguien entre a la dirección principal
@app.route('/')
def inicio():
    # Esta línea busca el archivo index.html dentro de la carpeta 'templates'
    return render_template('index.html')

# Iniciamos el servidor
if __name__ == '__main__':
    app.run(debug=True)
    
    