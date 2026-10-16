"""Optional AI OCR correction: a local Ollama vision model re-reads a page image and
returns cleaned text, in place of Tesseract's raw output. Tesseract still provides the
word boxes used for tables and layout; this only improves the text used for field
matching. Any failure (model missing, Ollama down, bad response) returns None so callers
can fall back to Tesseract's own text.
"""

import base64

import requests

OCR_PROMPT = (
	"Read every word of text visible in this document image, exactly as printed, in its "
	"original reading order and language (Arabic or English). Output only the transcribed "
	"text with no commentary, no translation, and no markdown formatting."
)

TIMEOUT_SECONDS = 120


def recognize_png_ai(png: bytes, url: str, model: str) -> str | None:
	"""Returns cleaned text for a page image, or None if the model could not be used."""
	if not url or not model:
		return None
	try:
		response = requests.post(
			f"{url.rstrip('/')}/api/chat",
			timeout=TIMEOUT_SECONDS,
			json={
				"model": model,
				"messages": [
					{
						"role": "user",
						"content": OCR_PROMPT,
						"images": [base64.b64encode(png).decode("ascii")],
					}
				],
				"stream": False,
				"options": {"temperature": 0},
			},
		)
		response.raise_for_status()
		text = response.json()["message"]["content"]
	except (requests.RequestException, KeyError, ValueError):
		return None
	text = text.strip()
	return text or None
