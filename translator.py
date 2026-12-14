import requests
import csv
import io
import re

SHEET_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRBKIn2BklfnZ0l5hVy8uctmo0P05qi6mpEzCeqGHII8tOqicraHEiC96-OWsZ_XVj181g4icmz2HWL/pub?gid=0&single=true&output=csv"

def load_dictionary():
	response = requests.get(SHEET_URL)
	response.raise_for_status()

	reader = csv.DictReader(
		io.StringIO(response.text.lstrip("\ufeff"))
	)
	headers = {
		h.strip().lstrip("\ufeff").lower(): h
		for h in reader.fieldnames
	}

	print("Google Sheets columns found:", list(headers.keys()))

	if "english" not in headers or "luxalope" not in headers:
		raise ValueError(
			"Could not find English and Luxalope columns. "
			f"Found: {list(headers.keys())}"
		)

	dictionary = {}

	for row in reader:
		english = row["english"].strip().lower()
		luxalope = row["luxalope"].strip()

		if english and luxalope:
			dictionary[english] = luxalope

	return dictionary



def translate(text):
	dictionary = load_dictionary()

	def replace_word(match):
		word = match.group()
		result = dictionary.get(word.lower())

		if result is None:
			return word

		if word.isupper():
			return result.upper()

		if word.istitle():
			return result.capitalize()

		return result

	return re.sub(r"\b[A-Za-z]+\b", replace_word, text)