import runpy
from pathlib import Path

# Exercise the parser without loading transcription or video dependencies.
parser_path = Path(__file__).resolve().parents[1] / "captacity" / "segment_parser.py"
parse = runpy.run_path(str(parser_path))["parse"]


def test_consecutive_fragments_keep_the_last_end():
    words = [
        {"word": text, "start": i, "end": i + 1}
        for i, text in enumerate([" qu", "'", "un", " test"])
    ]
    captions = parse([{"words": words}], lambda _: True)
    assert captions[0]["text"] == " qu'un test"
    assert captions[0]["words"] == [
        {"word": " qu'un", "start": 0, "end": 3},
        {"word": " test", "start": 3, "end": 4},
    ]
