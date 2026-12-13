from typing import Callable

def has_partial_sentence(text):
    words = text.split()
    if len(words) >= 2:
        prev_word = text.split()[-2].strip()
        if prev_word[-1] == ".":
            return True
    return False

def parse(
    segments: list[dict],
    fit_function: Callable,
    allow_partial_sentences: bool = False,
):
    captions = []
    caption = {
        "start": None,
        "end": 0,
        "words": [],
        "text": "",
    }

    for segment in segments:
        # Keep joining consecutive pieces to the same word, including punctuation.
        merged = []
        for piece in segment["words"]:
            if merged and not piece["word"].startswith(" "):
                merged[-1]["word"] += piece["word"]
                merged[-1]["end"] = piece["end"]
            else:
                merged.append(piece.copy())

        for word in merged:
            if caption["start"] is None:
                caption["start"] = word["start"]

            text = caption["text"]+word["word"]

            caption_fits = allow_partial_sentences or not has_partial_sentence(text)
            caption_fits = caption_fits and fit_function(text)

            if caption_fits:
                caption["words"].append(word)
                caption["end"] = word["end"]
                caption["text"] = text
            else:
                captions.append(caption)
                caption = {
                    "start": word["start"],
                    "end": word["end"],
                    "words": [word],
                    "text": word["word"],
                }

    captions.append(caption)

    return captions
