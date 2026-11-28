# Hash table with chaining: 5 buckets, keys hashed by summing their character codes.
#
# From the repo root:
#   REPL:  python3 -i source/data_structures/1_arrays_and_strings/hash_maps.py
#          PYTHON_BASIC_REPL=1 python3 -i source/data_structures/1_arrays_and_strings/hash_maps.py
#   Tests: uv run --with pytest pytest source/data_structures/1_arrays_and_strings/test_hash_maps.py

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

    def __setitem__(self, key: str, value: int) -> None:
        self.put(key, value)

    def __getitem__(self, key: str) -> int:
        return self.get(key)

    def __delitem__(self, key: str) -> None:
        self.delete(key)

    def __contains__(self, key: str) -> bool:
        try:
            self.get(key)
        except KeyError:
            return False
        return True

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        pairs = ", ".join(f"{key!r}: {value!r}" for bucket in self.buckets for key, value in bucket)
        return f"HashMap({{{pairs}}})"

    @staticmethod
    def _hash_function(key: str, bucket_count: int) -> int:
        ascii_total: int = 0
        
        for char in key:
            ascii_total += ord(char)

        return ascii_total % bucket_count
