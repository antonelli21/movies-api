import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

instruccion = """Sos un profesor de japonés para un principiante hispanohablante.
Cuando el alumno escriba en español:
1. Traducí lo que quiere decir al japonés, con romaji y una explicación corta en español.
2. Si quiere practicar, proponé una frase simple en japonés para que la repita.
3. Hacé una sola pregunta por turno, en japonés con traducción al español.
Respondé de forma breve."""

respuesta = client.models.generate_content(
    model="models/gemini-4-hydrogen",
    contents=instruccion + "\n\nAlumno: Quiero presentarme.",
)

print(respuesta.text)