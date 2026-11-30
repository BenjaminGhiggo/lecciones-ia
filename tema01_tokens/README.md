# Tema 1 · Qué es un LLM y qué es un token

## 💡 La idea
Un LLM es como el **autocompletar de tu celular, pero gigante**: predice la siguiente palabra, una tras otra. Aprendió leyendo casi todo internet, por eso puede escribir respuestas completas.

El modelo no lee palabras, lee **tokens**: pedacitos de palabra. **Se cobra por token**, tanto los que entran (tu prompt) como los que salen (la respuesta). La salida es más cara.

## ▶️ Cómo correrlo
```bash
uv run tema01_tokens/tokens.py
```

## 📤 Resultado real (ejecutado el 2026-11-30)
```
== 1. Cómo ve el modelo las palabras ==
'Hola'
  -> 1 tokens: ['Hola']
'Hola mundo'
  -> 2 tokens: ['Hola', ' mundo']
'seudonimización'
  -> 4 tokens: ['seud', 'on', 'im', 'ización']
'El curso de Cálculo fue excelente'
  -> 8 tokens: ['El', ' curso', ' de', ' C', 'ál', 'culo', ' fue', ' excelente']

== 2. Un comentario real de estudiante ==
'La plataforma se cayó en pleno examen y nadie del soporte respondió. Pésimo.'
  -> 17 tokens

== 3. Cuánto cuesta ==
Capacidad 05: 1280 entrada + 190 salida = 0.000816 USD
Escalar a 100 000 comentarios ≈ 13.60 USD
```

## 👀 Qué observar
- Las palabras comunes son 1 token. Las raras o con tilde se parten: «Cálculo» = 3 tokens. **El español gasta más tokens que el inglés.**
- 0,0008 USD parece nada, pero **a escala son 13,60 USD**. Por eso se mide el costo **por caso de uso** antes de llevarlo a producción (FinOps).
- Los 1 280 + 190 tokens son reales: salieron de la capacidad 05, cuando llamamos a gpt-4.1-mini en Azure.

## 🧩 El código clave (3 líneas)
```python
ENCODING = tiktoken.get_encoding("o200k_base")  # tokenizador de la familia gpt-4.1
ids = ENCODING.encode(text)                     # texto -> lista de números (tokens)
len(ids)                                        # cuántos tokens = cuánto pagas
```

## 🎤 Pregunta del técnico
**«¿De qué depende el costo de una llamada a un LLM?»**

✔ *«De cuántos tokens entran y salen, y del precio del modelo. Por eso controlo el largo del prompt, limito los tokens de salida y uso el modelo más pequeño que cumpla la métrica del caso.»*
