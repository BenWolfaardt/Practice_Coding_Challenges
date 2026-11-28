# Trees and Graphs

## Types of Trees

### Notes

### Trees vs. Binary Trees

A tree, any number of children:

```mermaid
flowchart TB
    t1["1"] --> t2["2"] & t3["3"] & t4["4"]
    t2 --> t5["5"] & t6["6"]
    t4 --> t7["7"]
```

A binary tree, at most two children:

```mermaid
flowchart TB
    b1["1"] --> b2["2"] & b3["3"]
    b2 --> b4["4"] & b5["5"]
```

### Binary Tree vs. Binary Search Tree

A binary search tree:

```mermaid
flowchart TB
    v8["8"] --> v4["4"] & v10["10"]
    v4 --> v2["2"] & v6["6"]
    v10 --> vn["None"] & v20["20"]
    class vn empty
    classDef empty fill:none,stroke-dasharray:3 3
```

Not a binary search tree:

```mermaid
flowchart TB
    i8["8"] --> i4["4"] & i10["10"]
    i4 --> i2["2"] & i12["12"]
    i10 --> inn["None"] & i20["20"]
    class inn empty
    class i12 bad
    classDef empty fill:none,stroke-dasharray:3 3
    classDef bad fill:#cf222e,stroke:#cf222e,color:#fff
```

The rule is `every left descendant <= node < every right descendant`. In the second tree, `12 > 4` holds between parent and child, but 12 sits in 8's left subtree and `12 > 8`. Checking only parent against child misses it.

### Balanced vs. Unbalanced

Insert 3, 2, 4, 1, 5, three levels:

```mermaid
flowchart TB
    a3["3"] --> a2["2"] & a4["4"]
    a2 --> a1["1"] & an1["None"]
    a4 --> an2["None"] & a5["5"]
    class an1,an2 empty
    classDef empty fill:none,stroke-dasharray:3 3
```

Insert 1, 2, 3, 4, 5, five levels:

```mermaid
flowchart TB
    u1["1"] --> un1["None"] & u2["2"]
    u2 --> un2["None"] & u3["3"]
    u3 --> un3["None"] & u4["4"]
    u4 --> un4["None"] & u5["5"]
    class un1,un2,un3,un4 empty
    classDef empty fill:none,stroke-dasharray:3 3
```

Same five keys, same insert algorithm. Sorted input turns a plain BST into a linked list. Trees that rebalance themselves are in the book's Advanced Topics: AVL Trees and Red-Black Trees.

### Complete Binary Trees

Complete, not full:

```mermaid
flowchart TB
    c1["1"] --> c2["2"] & c3["3"]
    c2 --> c4["4"] & c5["5"]
    c3 --> c6["6"] & cn["None"]
    class cn empty
    classDef empty fill:none,stroke-dasharray:3 3
```

### Full Binary Trees

Full, not complete:

```mermaid
flowchart TB
    f1["1"] --> f2["2"] & f3["3"]
    f3 --> f4["4"] & f5["5"]
```

### Perfect Binary Trees

Perfect, so both complete and full:

```mermaid
flowchart TB
    p1["1"] --> p2["2"] & p3["3"]
    p2 --> p4["4"] & p5["5"]
    p3 --> p6["6"] & p7["7"]
```

| tree | complete: levels filled left to right | full: every node has 0 or 2 children | perfect: both, all leaves on one level |
| --- | --- | --- | --- |
| complete, not full | yes | no, 3 has one child | no |
| full, not complete | no, 3 has children while 2 has none | yes | no |
| perfect | yes | yes | yes |

### Implementation

```python

```

## Binary Tree Traversal

### Notes

### Visit Orders

```mermaid
flowchart TB
    n8["8"] --> n4["4"] & n10["10"]
    n4 --> n2["2"] & n6["6"]
    n10 --> nn["None"] & n20["20"]
    class nn empty
    classDef empty fill:none,stroke-dasharray:3 3
```

| traversal | visits | result |
| --- | --- | --- |
| in-order | left, node, right | 2, 4, 6, 8, 10, 20 |
| pre-order | node, left, right | 8, 4, 2, 6, 10, 20 |
| post-order | left, right, node | 2, 6, 4, 20, 10, 8 |

In-order on a BST returns the keys sorted. Pre-order visits the root first, post-order last.

### Implementation

```python

```

## Binary Heaps (Min-Heaps and Max-Heaps)

### Notes

### Insert

Step 1, insert 2 at the next spot on the bottom level, filling left to right:

```mermaid
flowchart TB
    a3["3"] --> a9["9"] & a5["5"]
    a9 --> a12["12"] & a10["10"]
    a5 --> a8["8"] & a2["2"]
    class a2 hl
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
```

Step 2, 2 is smaller than its parent 5, swap:

```mermaid
flowchart TB
    b3["3"] --> b9["9"] & b2["2"]
    b9 --> b12["12"] & b10["10"]
    b2 --> b8["8"] & b5["5"]
    class b2 hl
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
```

Step 3, 2 is smaller than its parent 3, swap:

```mermaid
flowchart TB
    c2["2"] --> c9["9"] & c3["3"]
    c9 --> c12["12"] & c10["10"]
    c3 --> c8["8"] & c5["5"]
    class c2 hl
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
```

The new key bubbles up while it is smaller than its parent: at most one swap per level. Python: `heapq.heappush`.

### Extract Minimum Element

Step 1, remove 2 and move the bottommost, rightmost element, 5, to the root:

```mermaid
flowchart TB
    d5["5"] --> d9["9"] & d3["3"]
    d9 --> d12["12"] & d10["10"]
    d3 --> d8["8"] & dn["None"]
    class d5 hl
    class dn empty
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
    classDef empty fill:none,stroke-dasharray:3 3
```

Step 2, 5 is larger than its smaller child 3, swap:

```mermaid
flowchart TB
    e3["3"] --> e9["9"] & e5["5"]
    e9 --> e12["12"] & e10["10"]
    e5 --> e8["8"] & en["None"]
    class e5 hl
    class en empty
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
    classDef empty fill:none,stroke-dasharray:3 3
```

The moved key bubbles down, always swapping with the smaller child so the new parent is no larger than either child. It stops at 5 because its only child, 8, is larger. Python: `heapq.heappop`.

### Implementation

```python

```

## Tries (Prefix Trees)

### Notes

### Shared Prefixes

```mermaid
flowchart TB
    root(("root")) --> c["c"] & d["d"]
    c --> ca["a"]
    ca --> car["r"] & cat["t"]
    car --> cart["t"]
    d --> dd["o"]
    dd --> dog["g"]
    class car,cart,cat,dd,dog word
    classDef word fill:#1a7f37,stroke:#1a7f37,color:#fff
```

Words: car, cart, cat, do, dog. Green nodes end a word. The book marks this either with a `*` child node (a "null node") or with a boolean `terminates` flag on the node; the green nodes here are the flag version. It is what makes "do" a word and "ca" only a prefix.

### Implementation

```python

```

## Graphs

### Notes

### The Example Graph

```mermaid
flowchart LR
    A --- B & C & D
    B --- E
    C --- F
    E --- G
    F --- G
```

Undirected, 7 nodes, 7 edges. Every diagram below uses it.

### Adjacency List

| node | neighbours |
| --- | --- |
| A | B, C, D |
| B | A, E |
| C | A, F |
| D | A |
| E | B, G |
| F | C, G |
| G | E, F |

Undirected, so each edge is stored twice: 14 entries for 7 edges. Python: `dict[str, list[str]]`.

### Adjacency Matrices

| | A | B | C | D | E | F | G |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| B | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| C | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| D | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| F | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| G | 0 | 0 | 0 | 0 | 1 | 1 | 0 |

`matrix[u][v] = 1` when an edge joins u and v. Undirected, so it is symmetric about the diagonal: 49 cells to hold 7 edges.

### Implementation

```python

```

## Graph Search

### Notes

### Depth-First Search (DFS)

```mermaid
flowchart TB
    A["A · 1"] --> B["B · 2"] --> E["E · 3"] --> G["G · 4"] --> F["F · 5"] --> C["C · 6"]
    A --> D["D · 7"]
    A -.- C
```

Recursive, neighbours in alphabetical order. DFS follows one path as deep as it goes before backing up: A, B, E, G, F, C, then back to A for D. Solid edges are the ones DFS travelled; the dotted A to C edge was skipped because C was already visited.

### Breadth-First Search (BFS)

```mermaid
flowchart TB
    A["A · 1"] --> B["B · 2"] & C["C · 3"] & D["D · 4"]
    B --> E["E · 5"]
    C --> F["F · 6"]
    E --> G["G · 7"]
    F -.- G
```

| step | dequeue | enqueue | queue after |
| --- | --- | --- | --- |
| 1 | A | B, C, D | `[B, C, D]` |
| 2 | B | E | `[C, D, E]` |
| 3 | C | F | `[D, E, F]` |
| 4 | D | | `[E, F]` |
| 5 | E | G | `[F, G]` |
| 6 | F | G already seen | `[G]` |
| 7 | G | | `[]` |

BFS visits everything one hop away before anything two hops away, so each row of the diagram is one distance from A: B, C, D at 1, E and F at 2, G at 3. It runs on the [queue](3_stacks_and_queues.md#implementing-a-queue). Shortest paths in a weighted graph need Dijkstra's Algorithm, in the book's Advanced Topics.

### Bidirectional Search

```mermaid
flowchart LR
    A --- B & C & D
    B --- E
    C --- F
    E --- G
    F --- G
    class A,B,C,D fwd
    class F,G bwd
    class E meet
    linkStyle 0,3,5 stroke-width:4px
    classDef fwd fill:#0969da,stroke:#0969da,color:#fff
    classDef bwd fill:#1a7f37,stroke:#1a7f37,color:#fff
    classDef meet fill:#9a6700,stroke:#9a6700,color:#fff
```

Shortest path from A to G. Two BFS runs advance one layer per round: from A (blue) to B, C, D, and from G (green) to E, F. In round two, A's side expands B, reaches E, which G's side already holds (amber), and the bold path A, B, E, G is found. Each side searched half the distance.

### Implementation

```python

```
