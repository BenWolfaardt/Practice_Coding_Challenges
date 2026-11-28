# Roadmap

The notes in `source/` follow the chapters and sections of Cracking the Coding Interview, 6th Edition. This file lists sections the book does not have that would help a reader, and where each would go.

## Data Structures

### Core

Gaps a reader meets while working through the book's data structure chapters in Python.

| Section | Where | Covers |
| --- | --- | --- |
| Python Built-ins | A page beside the four chapters | Which built-in implements each structure, and where its costs differ from the textbook: `list` is a resizable array whose `pop(0)` is O(n), `dict` and `set` are hash tables, `collections.deque` is the O(1) queue, `heapq` is a binary heap on a plain `list`, and `bisect` keeps a sorted `list` where Java would use a balanced tree. Python has no built-in linked list, tree or trie. The Python counterpart of the book's Collection Framework section in Chapter 13, which covers Java. |
| Arrays in Memory | Before Hash Tables in [Arrays and Strings](source/data_structures/1_arrays_and_strings.md) | Contiguous layout, `address(i) = base + i * size`, and why indexing is O(1). A Python `list` holds references to objects, not the values themselves. Hash tables are an array of buckets and resizable arrays are an array that grows, so both build on it. |
| Matrices | After Arrays in Memory in [Arrays and Strings](source/data_structures/1_arrays_and_strings.md) | Row-major layout, `address(r, c) = base + (r * cols + c) * size`, and the Python list of lists. The trap: `[[0] * n] * m` repeats one row object `m` times, so writing one cell changes that column in every row. |
| Strings and Character Sets | After Matrices in [Arrays and Strings](source/data_structures/1_arrays_and_strings.md) | ASCII's 128 characters against Unicode's code points, and Python's `str` as an immutable sequence of code points (`ord`, `chr`). It decides whether characters can be counted in a fixed 128-slot array or need a hash table. |
| Resizing a Hash Table | After Hash Tables in [Arrays and Strings](source/data_structures/1_arrays_and_strings.md) | With a fixed number of buckets, chains keep growing as keys arrive, so lookups drift towards O(n). Hash tables usually track the load factor, the number of keys per bucket, and past a threshold allocate more buckets and re-hash every key into them. The argument that keeps ArrayList appends O(1) on average applies here too. |
| Dummy Head Node | After Deleting a Node from a Singly Linked List in [Linked Lists](source/data_structures/2_linked_lists.md) | A placeholder node before `head`, so inserting or deleting at the front stops being a special case. The book's `deleteNode` needs a separate branch for the head. |
| Array-Backed Stacks, Queues and Deques | After Implementing a Queue in [Stacks and Queues](source/data_structures/3_stacks_and_queues.md) | Stacks and queues on contiguous storage instead of nodes. A Python `list` is an array-backed stack, a circular buffer gives a fixed-capacity queue with O(1) add and remove, and a deque adds and removes at both ends. |
| Binary Search Tree Operations | After Binary Tree vs. Binary Search Tree in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | Search, insert and delete, with delete's three cases: a leaf, one child, and two children, where the node is replaced by its in-order successor. The chapter defines a BST but does not walk through its operations. |
| Iterative Traversals | After Binary Tree Traversal in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | The three depth-first orders with an explicit stack, and level-order traversal with a queue. Ties Stacks and Queues to trees, and avoids Python's recursion limit: recursive in-order fails on a sorted-insert BST of 999 keys (Python 3.13, default limit 1000). Applies the book's Recursive vs. Iterative Solutions, in Chapter 8, to traversal. |
| Heap Array Representation | Before Insert in Binary Heaps (Min-Heaps and Max-Heaps) in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | A complete tree stored level by level in a list: the children of index `i` sit at `2*i + 1` and `2*i + 2`, its parent at `(i - 1) // 2`. Building a heap from `n` items this way takes O(n), not O(n log n). It is how `heapq` stores a heap, and how a Python implementation of insert and extract-min is usually written. |
| Priority Queues | After Binary Heaps in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | The abstract type a heap implements: insert, and remove the smallest. Python: `heapq`, or `queue.PriorityQueue` when several threads share it. |
| Weighted Graphs and Edge Lists | After Adjacency Matrices in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | A weight on every edge in both of the book's representations, plus the edge list as a third representation. Dijkstra's Algorithm, in the book's Advanced Topics, needs the weights. |
| Grids as Graphs | After Graph Search in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | A matrix of cells is a graph where each cell has up to four neighbours, searched with DFS or BFS without building an adjacency list. |
| Union-Find | After Graphs in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | Disjoint sets with near-constant amortized `find` and `union`, answering "are these two nodes connected?" without a search. |

### Wider Coverage

Structures past the scope of interview prep that show up in real systems.

| Section | Where | Covers |
| --- | --- | --- |
| Bloom Filters | After Hash Tables in [Arrays and Strings](source/data_structures/1_arrays_and_strings.md) | Set membership in a small bit array: false positives are possible, false negatives never. Ethereum block headers carry one for their logs. |
| Skip Lists | At the end of [Linked Lists](source/data_structures/2_linked_lists.md) | Linked lists with express lanes, giving O(log n) expected search, insert and delete without rebalancing. Redis uses them for sorted sets. |
| B-Trees | After Balanced vs. Unbalanced in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | Balanced trees with many keys per node, so a lookup reads few disk pages. The structure behind most relational database indexes. |
| Segment Trees and Fenwick Trees | After Binary Heaps in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | Range queries such as sum or minimum, with point updates, both in O(log n). A plain prefix-sum array answers in O(1) but needs O(n) per update. |
| Radix Trees and Merkle Trees | After Tries in [Trees and Graphs](source/data_structures/4_trees_and_graphs.md) | A radix tree merges chains of single-child trie nodes into one edge. A Merkle tree hashes children into their parent, so one root hash commits to every leaf. Ethereum stores its state in a Merkle Patricia trie, which combines the two. |
