import os
from flask import Flask, request, jsonify, render_template
# Importamos la función de TU archivo humanizador.py
from humanizador import procesar_texto_con_ia

app = Flask(__name__)

@app.route('/')
def index():
    # Renderiza el archivo HTML separado
    return render_template('index.html')

@app.route('/api/humanizar', methods=['POST'])
def api_humanizar():
    datos = request.json
    texto_entrada = datos.get("texto", "")
    
    # Llamamos a tu lógica que está en el otro archivo
    resultado = procesar_texto_con_ia(texto_entrada)
    
    return jsonify({"resultado": resultado})

if __name__ == '__main__':
    print("="*60)
    print("🚀 INICIANDO SERVIDOR WEB LOCAL (VERSIÓN TESISTA) 🚀")
    print("Abre tu navegador y entra a: http://127.0.0.1:5000")
    print("="*60)
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)