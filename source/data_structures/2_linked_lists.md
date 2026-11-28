# Linked Lists

## Creating a Linked List

### Notes

### Singly Linked

```mermaid
---
config: {flowchart: {minNodeWidth: 0}}
---
flowchart LR
    head(["head"]):::ptr -.-> n1["1"] -->|next| n2["2"] -->|next| n3["3"] -->|next| nl["None"]:::empty
    classDef ptr fill:none,stroke:none
    classDef empty fill:none,stroke-dasharray:3 3
```

Each node holds `data` and `next`. The list is only reachable through `head`, and the last `next` is `None`.

### Doubly Linked

```mermaid
flowchart LR
    d1["1<br/>head"] <--> d2["2"] <--> d3["3<br/>tail"]
```

Each `<-->` is a `next` one way and a `prev` the other. `head.prev` and `tail.next` are `None`.

### Implementation

```python

```

## Deleting a Node from a Singly Linked List

### Notes

### Rewiring the Pointer

```mermaid
---
config: {flowchart: {minNodeWidth: 0}}
---
flowchart LR
    head(["head"]):::ptr -.-> n1["1"] --> n2["2 (prev)"] -.->|"old next"| n3["3"]:::bad --> n4["4"] --> nl["None"]:::empty
    n2 ==>|"prev.next = prev.next.next"| n4
    classDef ptr fill:none,stroke:none
    classDef empty fill:none,stroke-dasharray:3 3
    classDef bad fill:#cf222e,stroke:#cf222e,color:#fff
```

Deleting 3: walk to the node before it and point its `next` past it. Nothing references 3 afterwards, so it is reclaimed. Deleting the head has no `prev`: it is `head = head.next`. In a doubly linked list, `n4.prev` must be updated too, and a list that keeps a tail pointer must update it when the last node goes.

### Implementation

```python

```

## The "Runner" Technique

### Notes

### Slow and Fast Pointers

```mermaid
---
config: {flowchart: {minNodeWidth: 0}}
---
flowchart LR
    a1["a1"] --> a2["a2"] --> a3["a3"] --> b1["b1<br/>slow"]:::hl --> b2["b2"] --> b3["b3"] --> nl["None<br/>fast"]:::empty
    classDef empty fill:none,stroke-dasharray:3 3
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
```

| iteration | `slow` | `fast` |
| --- | --- | --- |
| start | a1 | a1 |
| 1 | a2 | a3 |
| 2 | a3 | b2 |
| 3 | b1 | None |

Loop: `while fast and fast.next`, moving `slow` one node and `fast` two. When `fast` runs off the end, `slow` sits at the start of the second half. The book calls `fast` p1 and `slow` p2.

### Weaving the Halves

```mermaid
---
config: {flowchart: {minNodeWidth: 0}}
---
flowchart LR
    a1["a1"] --> b1["b1"] --> a2["a2"] --> b2["b2"] --> a3["a3"] --> b3["b3"] --> nl["None"]:::empty
    class b1,b2,b3 hl
    classDef empty fill:none,stroke-dasharray:3 3
    classDef hl fill:#0969da,stroke:#0969da,color:#fff
```

The book's example: once `slow` marks `b1`, `fast` goes back to the front, and each step takes `slow`'s node and inserts it after `fast`, weaving `a1 → a2 → a3 → b1 → b2 → b3` into the list above.

### Implementation

```python

```

## Recursive Problems

### Notes

### Call Stack

```mermaid
flowchart TB
    c1["length(1→2→3)<br/>returns 1 + 2 = 3"] -->|calls| c2["length(2→3)<br/>returns 1 + 1 = 2"]
    c2 -->|calls| c3["length(3)<br/>returns 1 + 0 = 1"]
    c3 -->|calls| c4["length(None)<br/>base case<br/>returns 0"]:::ok
    classDef ok fill:#1a7f37,stroke:#1a7f37,color:#fff
```

Each call waits for the one below it to return, so a list of n nodes holds n frames on the [call stack](3_stacks_and_queues.md#implementing-a-stack) at the deepest point.

### Implementation

```python

```
