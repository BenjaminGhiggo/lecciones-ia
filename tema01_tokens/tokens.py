"""Tema 1: what a token is and how it turns into money.

Run: uv run tema01_tokens/tokens.py
"""

import tiktoken

# o200k_base is the tokenizer used by the gpt-4.1 / gpt-4o model family.
ENCODING = tiktoken.get_encoding("o200k_base")

# Real Azure prices for gpt-4.1-mini (USD per 1M tokens), captured in capability 05.
PRICE_INPUT_PER_M = 0.40
PRICE_OUTPUT_PER_M = 1.60


def show_tokens(text: str) -> int:
    """Print how the model 'sees' a text: the pieces it splits it into."""
    ids = ENCODING.encode(text)
    pieces = [ENCODING.decode([i]) for i in ids]
    print(f"{text!r}")
    print(f"  -> {len(ids)} tokens: {pieces}")
    return len(ids)


def cost_usd(tokens_in: int, tokens_out: int) -> float:
    """Input and output are priced differently; output is 4x more expensive here."""
    return tokens_in / 1e6 * PRICE_INPUT_PER_M + tokens_out / 1e6 * PRICE_OUTPUT_PER_M


if __name__ == "__main__":
    print("== 1. Cómo ve el modelo las palabras ==")
    for text in ["Hola", "Hola mundo", "seudonimización", "El curso de Cálculo fue excelente"]:
        show_tokens(text)

    print("\n== 2. Un comentario real de estudiante ==")
    comment = "La plataforma se cayó en pleno examen y nadie del soporte respondió. Pésimo."
    n = show_tokens(comment)

    print("\n== 3. Cuánto cuesta ==")
    tokens_in, tokens_out = 1280, 190  # real usage from capability 05 (6 comments)
    print(f"Capacidad 05: {tokens_in} entrada + {tokens_out} salida = {cost_usd(tokens_in, tokens_out):.6f} USD")
    print(f"Escalar a 100 000 comentarios ≈ {cost_usd(tokens_in, tokens_out) / 6 * 100_000:.2f} USD")
