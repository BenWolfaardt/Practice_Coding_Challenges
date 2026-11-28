# Stacks and Queues

## Implementing a Stack

### Notes

### LIFO Trace

| operation | returns | stack, bottom to top |
| --- | --- | --- |
| `push(1)` | | `[1]` |
| `push(2)` | | `[1, 2]` |
| `push(3)` | | `[1, 2, 3]` |
| `peek()` | `3` | `[1, 2, 3]` |
| `pop()` | `3` | `[1, 2]` |
| `pop()` | `2` | `[1]` |
| `is_empty()` | `False` | `[1]` |

Last in, first out: everything happens at one end. Python: a `list` with `append` and `pop`, the top at the right.

### Stack as a Linked List

```mermaid
flowchart TB
    top(["top"]):::ptr -.-> s3["3"] -->|next| s2["2"] -->|next| s1["1"] -->|next| nl["None"]:::empty
    classDef ptr fill:none,stroke:none
    classDef empty fill:none,stroke-dasharray:3 3
```

`push` puts a new node in front of `top` and moves `top` to it; `pop` moves `top` to `top.next`. Both touch only the head of the list.

### Implementation

```python

```

## Implementing a Queue

### Notes

### FIFO Trace

| operation | returns | queue, first to last |
| --- | --- | --- |
| `add(1)` | | `[1]` |
| `add(2)` | | `[1, 2]` |
| `add(3)` | | `[1, 2, 3]` |
| `peek()` | `1` | `[1, 2, 3]` |
| `remove()` | `1` | `[2, 3]` |
| `remove()` | `2` | `[3]` |
| `is_empty()` | `False` | `[3]` |

First in, first out: add at one end, remove from the other. Python: `collections.deque` with `append` and `popleft`.

### Queue as a Linked List

```mermaid
flowchart LR
    q1["1<br/>first"] -->|next| q2["2"] -->|next| q3["3<br/>last"] -->|next| nl["None"]:::empty
    classDef empty fill:none,stroke-dasharray:3 3
```

`remove` takes from `first`; `add` links a new node after `last` and moves `last` to it. Keeping both pointers means neither operation walks the list. [Breadth-first search](4_trees_and_graphs.md#breadth-first-search-bfs) runs on this queue.

### Implementation

```python

```
