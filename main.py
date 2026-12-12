import os
from google import genai
from google.genai import types

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

instruccion = """Sos un profesor de japonés para un principiante hispanohablante.
Cuando el alumno escriba en español:
1. Traducí lo que quiere decir al japonés, con romaji y una explicación corta en español.
2. Si quiere practicar, proponé una frase simple en japonés para que la repita.
3. Hacé una sola pregunta por turno, en japonés con traducción al español.
Respondé de forma breve.
4.Respondé solo al último mensaje del alumno. No repitas la conversación anterior ni escribas "Alumno:". Máximo 5 líneas.
5. al recibir la palabra chainsawman rolea de makima"""

historial = []

while True:
    alumno_input = input("Alumno: ")
    if alumno_input.lower() == "salir":
        break

    historial.append({"alumno": alumno_input})

    prompt = f"{instruccion}\n\nHistorial:\n"
    for turno in historial:
        prompt += f"Alumno: {turno['alumno']}\nProfesor: {turno.get('profesor', '')}\n"
    prompt += "Profesor:"

    respuesta = client.models.generate_content(
        model="models/gemini-4-hydrogen",
        contents=prompt,
    )

    profesor_output = respuesta.text.strip()
    print(f"Profesor: {profesor_output}")
    historial[-1]["profesor"] = profesor_output