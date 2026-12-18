from flask import Flask, request, jsonify, send_file
import pandas as pd
import io

app = Flask(__name__)


@app.route("/generar-excel", methods=["POST"])
def generar_excel():
    datos_json = request.get_json()

    if not datos_json or "filas" not in datos_json:
        return jsonify({"error": "Falta la lista 'filas' en el JSON"}), 400

    tabla = pd.DataFrame(datos_json["filas"])

    archivo_memoria = io.BytesIO()
    with pd.ExcelWriter(archivo_memoria, engine="openpyxl") as writer:
        tabla.to_excel(writer, index=False, sheet_name="Ventas")

    archivo_memoria.seek(0)

    return send_file(
        archivo_memoria,
        as_attachment=True,
        download_name="reporte_generado.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


if __name__ == "__main__":
    app.run(port=5000, debug=True)
