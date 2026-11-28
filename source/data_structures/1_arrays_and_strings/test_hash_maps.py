import pytest

from hash_maps import HashMap


@pytest.fixture
def hash_map() -> HashMap:
    return HashMap([("is", 5), ("no", 4), ("cat", 3), ("abc", 1), ("cab", 2)])


def test_starts_empty_without_pairs() -> None:
    assert "cat" not in HashMap()


def test_get_returns_value() -> None:
    hash_map = HashMap([("cat", 3)])
    assert hash_map.get("cat") == 3


def test_get_finds_both_keys_in_a_shared_bucket(hash_map: HashMap) -> None:
    assert hash_map.get("abc") == 1
    assert hash_map.get("cab") == 2


def test_get_missing_key_raises(hash_map: HashMap) -> None:
    with pytest.raises(KeyError):
        hash_map.get("dog")


def test_put_adds_new_key(hash_map: HashMap) -> None:
    hash_map.put("dog", 13)
    assert hash_map.get("dog") == 13


def test_put_existing_key_replaces_value(hash_map: HashMap) -> None:
    hash_map.put("cat", 9)
    assert hash_map.get("cat") == 9


def test_delete_removes_key(hash_map: HashMap) -> None:
    hash_map.delete("abc")
    with pytest.raises(KeyError):
        hash_map.get("abc")


def test_delete_keeps_other_key_in_shared_bucket(hash_map: HashMap) -> None:
    hash_map.delete("abc")
    assert hash_map.get("cab") == 2


def test_delete_missing_key_raises(hash_map: HashMap) -> None:
    with pytest.raises(KeyError):
        hash_map.delete("zzz")


def test_delete_same_key_twice_raises(hash_map: HashMap) -> None:
    hash_map.delete("abc")
    with pytest.raises(KeyError):
        hash_map.delete("abc")


def test_square_brackets_set_and_get(hash_map: HashMap) -> None:
    hash_map["dog"] = 13
    assert hash_map["dog"] == 13


def test_square_brackets_missing_key_raises(hash_map: HashMap) -> None:
    with pytest.raises(KeyError):
        hash_map["dog"]


def test_del_removes_key(hash_map: HashMap) -> None:
    del hash_map["cat"]
    assert "cat" not in hash_map


def test_in_checks_membership(hash_map: HashMap) -> None:
    assert "cat" in hash_map
    assert "dog" not in hash_map


def test_repr_lists_pairs(hash_map: HashMap) -> None:
    assert repr(hash_map) == "HashMap({'is': 5, 'no': 4, 'cat': 3, 'abc': 1, 'cab': 2})"


def test_len_counts_keys(hash_map: HashMap) -> None:
    assert len(HashMap()) == 0
    assert len(hash_map) == 5

    hash_map.put("dog", 13)
    assert len(hash_map) == 6

    hash_map.put("dog", 14)
    assert len(hash_map) == 6

    hash_map.delete("dog")
    assert len(hash_map) == 5
