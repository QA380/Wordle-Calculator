import english_words
def _get_word_set():
	candidates = [
		"english_words_set",
		"english_words",
		"english_words_lower_set",
		"english_words_alpha_set",
		"words",
	]
	for name in candidates:
		if hasattr(english_words, name):
			attr = getattr(english_words, name)
			if isinstance(attr, (set, list, tuple)):
				return set(attr)

	for name in dir(english_words):
		if "word" in name.lower() or "words" in name.lower():
			try:
				attr = getattr(english_words, name)
			except Exception:
				continue
			if isinstance(attr, (set, list, tuple)):
				return set(attr)

	return None

def check_word(word: str) -> bool:
	"""Return True if `word` exists in the english_words package."""
	word_set = _get_word_set()
	if word_set is None:
		raise RuntimeError(
			"Couldn't locate a word set inside the `english_words` package. "
			"Ensure `english-words` is installed and up to date."
		)
	return word.lower() in word_set

def main() -> None:
	w = input("Enter word: ").strip()
	try:
		exists = check_word(w)
	except RuntimeError as e:
		print(e)
		return
	if exists:
		print(f"\"{w}\" exists in the word list.")
	else:
		print(f"\"{w}\" NOT found in the word list.")

if __name__ == "__main__":
	main()
