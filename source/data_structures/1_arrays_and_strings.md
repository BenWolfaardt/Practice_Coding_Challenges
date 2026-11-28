# Arrays and Strings

## Hash Tables

### Notes

### Key to Index

```mermaid
flowchart LR
    key["key<br/>'cat'"] -->|"hash()"| code["hash code<br/>312"] -->|"% 5 buckets"| idx["index<br/>2"] --> bucket["bucket 2<br/>scan its chain"]
```

The example hash is the sum of the character codes: `99 + 97 + 116 = 312`. Deliberately weak, so anagrams collide. Python: `dict`.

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

`'abc'` and `'cab'` both hash to 294, so bucket 4 holds a chain and a lookup compares full keys along it. Bucket 3's chain is empty. Chaining is one way to handle collisions; the book covers the others in Advanced Topics, Hash Table Collision Resolution.

### Implementation

```python

```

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
