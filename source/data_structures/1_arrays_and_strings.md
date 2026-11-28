# Arrays and Strings

## Hash Tables

> [!IMPORTANT]
> A data structure that maps keys to values for highly efficient lookup.

Of the various implementations we'll discuss the simple example where we'll use an array of linked lists and a hash function.

### Notes

The below high level steps outline what happens in a simple hash map when inserting a key and value:

1. Compute the key's hash code.
2. Map the hash code to an index in the array.
3. Store the key and value in this index.

Noting,

1. A hash function applied to two different keys could result in the same hash code.
2. We'll use the simple hash function of `hash(key) % array_length`.
3. Due to some indexes having multiple key / value pairs (collisions) we use a linked list of keys and values.

### Key to Index

```mermaid
flowchart LR
    key["key<br/>'cat'"] -->|"hash()"| code["hash code<br/>312"] -->|"% 5 buckets"| idx["index<br/>2"] --> bucket["bucket 2<br/>scan its chain"]
```

1. We add up the ASCII code of each character to get the hash code.

   | char | code (`ord`) |
   | --- | --- |
   | `c` | 99 |
   | `a` | 97 |
   | `t` | 116 |
   | sum | 312 |

2. We map the hash code to an index with the remainder after dividing by the number of buckets.

   ```text
   hash code % buckets = index
   312 % 5 = 2
   ```

3. We store `'cat' : 3` in bucket 2. Below, `'abc'` and `'cab'` both add up to 294 and land in bucket 4, so that bucket's linked list holds both, and a lookup walks it comparing full keys.

> The example hash function is deliberately weak so that anagrams collide. Linked lists, called chaining, are one way to handle collisions; the CtCi book covers the others in Advanced Topics, Hash Table Collision Resolution.

### Collisions and Chaining

```mermaid
flowchart LR
    subgraph buckets ["array of 5 buckets"]
        b0["0"]
        b1["1"]
        b2["2"]
        b3["3"]
        b4["4"]
    end
    b0 --> e0["'is' : 5"]
    b1 --> e1["'no' : 4"]
    b2 --> e2["'cat' : 3"]
    b3 --> e3["None"]
    b4 --> e4a["'abc' : 1"] --> e4b["'cab' : 2"]
    class e4a,e4b hl
    class e3 empty
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
    classDef empty fill:none,stroke-dasharray:3 3
```

### Implementation

The buckets are Python lists standing in for the book's linked lists; the chaining logic is the same. The full version, with dict-style methods (`m[key]`, `del m[key]`, `key in m`, `len(m)`) and its tests, is in [hash_maps.py](1_arrays_and_strings/hash_maps.py) and [test_hash_maps.py](1_arrays_and_strings/test_hash_maps.py).

```python
BUCKETS_COUNT = 5


class HashMap:
    def __init__(self, pairs: list[tuple[str, int]] | None = None) -> None:
        self.bucket_count: int = BUCKETS_COUNT
        self._size: int = 0
        self.buckets: list[list[tuple[str, int]]] = [[] for _ in range(BUCKETS_COUNT)]

        if pairs is not None:
            for key, value in pairs:
                self.put(key, value)

    def put(self, key: str, value: int) -> None:
        index = self._hash_function(key, self.bucket_count)
        bucket = self.buckets[index]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = key, value
                return

        bucket.append((key, value))
        self._size += 1

    def get(self, key: str) -> int:
        index = self._hash_function(key, self.bucket_count)
        for k, v in self.buckets[index]:
            if k == key:
                return v

        raise KeyError(key)

    def delete(self, key: str) -> None:
        index = self._hash_function(key, self.bucket_count)
        bucket = self.buckets[index]

        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self._size -= 1
                return

        raise KeyError(key)

    @staticmethod
    def _hash_function(key: str, bucket_count: int) -> int:
        ascii_total: int = 0

        for char in key:
            ascii_total += ord(char)

        return ascii_total % bucket_count
```

| operation | average | worst |
| --- | --- | --- |
| `put` | O(1) | O(n) |
| `get` | O(1) | O(n) |
| `delete` | O(1) | O(n) |

The worst case is every key landing in one bucket, so each operation walks a single list of all n pairs. The O(1) average assumes the number of buckets grows with the keys (see Resizing a Hash Table in the [roadmap](../../ROADMAP.md)); with a fixed 5 buckets, each holds about n / 5 keys.

## ArrayList & Resizable Arrays

### Notes

### Growing by Doubling

| step | capacity | size | slots |
| --- | --- | --- | --- |
| full | 4 | 4 | `[10, 20, 30, 40]` |
| `append(50)` finds no free slot: allocate | 8 | 4 | `[_, _, _, _, _, _, _, _]` |
| copy 4 elements | 8 | 4 | `[10, 20, 30, 40, _, _, _, _]` |
| write 50 | 8 | 5 | `[10, 20, 30, 40, 50, _, _, _]` |

### Amortized Cost

| append # | array full before it? | elements copied | capacity after |
| --- | --- | --- | --- |
| 1 | no | 0 | 1 |
| 2 | yes | 1 | 2 |
| 3 | yes | 2 | 4 |
| 4 | no | 0 | 4 |
| 5 | yes | 4 | 8 |
| 6 to 8 | no | 0 | 8 |
| 9 | yes | 8 | 16 |
| 10 to 16 | no | 0 | 16 |
| 17 | yes | 16 | 32 |

Starting from capacity 1, seventeen appends copy `1 + 2 + 4 + 8 + 16 = 31` elements in total: fewer than two per append.

### Implementation

```python

```

## StringBuilder

### Notes

### Copy Cost

Naive, `s = s + w` for each word:

```mermaid
flowchart LR
    s1["'ab'<br/>copies 2"] --> s2["'abcd'<br/>copies 4"] --> s3["'abcdef'<br/>copies 6"]
    class s3 ok
    classDef ok fill:#1a7f37,stroke:#1a7f37,color:#fff
```

Builder, append the parts and join once:

```mermaid
flowchart LR
    p["parts<br/>'ab', 'cd', 'ef'"] --> j["'abcdef'<br/>copies 6"]
    class j ok
    classDef ok fill:#1a7f37,stroke:#1a7f37,color:#fff
```

Strings are immutable, so each `+` copies everything built so far. Characters copied: `2 + 4 + 6 = 12` naive, `6` with the builder, and the gap grows quadratically with the number of words. Python has no StringBuilder class: a list of parts and one `''.join()` is the idiom.

### Implementation

```python

```
