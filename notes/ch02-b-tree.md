# Ch 2: B-Tree

Source: Alex Petrov, *Database Internals*. Imported from [DBMS in Notion](https://app.notion.com/p/DBMS-3fdad2d40a40801ea9dbf0d70b4a6768) on 2026-12-30.

reason we DON’T use BSTs is because of:

- the balancing issue. If we end up in a worst case scenario all the nodes in one subtree it makes a query significantly more expensive

- no concept of locality, a node can be stored in a diff disk page than it’s parent

- low fanout (# of children per node) and inversely necessarily high height

B-Tree facts:

- B-Trees store N keys and hold up to N+1 pointers to children

- specifically B+-Tree entails that data is *only* stored in the leaf nodes

- keys are sorted, allowing us to search for indexes using binary search

- some B-Trees at the leaf level have pointers to simplify range scans and avoid having to go back to the parent to access a sibling

- lookup time

- M is the number of items in the tree, N is the number of keys per node, there are K times more nodes on each level
  - based on block transfers: $log_KM$
  - for just # of comparisons: $log_2M$

![Chapter figure](assets/figure-05.png)

splitting:

- when a leaf node is full, a new sibling node is created shifting all elements after the midpoint to the new sibling.

- when a non-leaf node is full, the split point is promoted to parent and then all elements greater than or equal to the split point are moved to the new sibling

- only when the splitting propagates all the way up to the root node do we actually see the tree increase in height. Otherwise it increases in size horizontally

- steps:

- allocate a new node
- move half the elements to the new node
- insert the new value accordingly
- to the parent of the split node, add a separator key and a pointer to the newly created node

- steps for deletion:

- copy all elements from right node to the left
- remove right node pointer from the parent or demote it (if it’s not a leaf node merge)
- delete the right node

- deletion can also propagate all the way up to the root
