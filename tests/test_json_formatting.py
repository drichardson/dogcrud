from dogcrud.core import data, jsonio


def test_ends_in_newline():
    assert data.format_json(b'{"one": 123}')[-1] == ord("\n")


def test_keys_sorted():
    json = data.format_json(
        b'{"b": 1, "z": 1, "a": { "subb": 2, "subz": 3, "suba": 4}}'
    )
    parsed_json = jsonio.loads(json)

    # Performing list(d) on a dictionary returns a list of all the keys used in the dictionary, in insertion order
    # https://docs.python.org/3/tutorial/datastructures.html#dictionaries
    assert list(parsed_json) == ["a", "b", "z"]

    assert list(parsed_json["a"]) == ["suba", "subb", "subz"]


def test_format_json_layout():
    assert data.format_json(b'{"b": {"d": 1, "c": 2}, "a": [1, 2]}') == (
        b'{\n  "a": [\n    1,\n    2\n  ],\n  "b": {\n    "c": 2,\n    "d": 1\n  }\n}\n'
    )


def test_non_ascii_is_not_escaped():
    assert data.format_json(b'{"name": "\\u00fc"}') == (
        '{\n  "name": "\u00fc"\n}\n'.encode()
    )


def test_dumps_is_compact():
    assert jsonio.dumps({"a": 1, "b": [2, 3]}) == b'{"a":1,"b":[2,3]}'
