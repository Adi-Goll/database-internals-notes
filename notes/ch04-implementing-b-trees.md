# Ch 4: Implementing B-Trees

Source: Alex Petrov, *Database Internals*. Imported from [DBMS in Notion](https://app.notion.com/p/DBMS-3fdad2d40a40801ea9dbf0d70b4a6768) on 2026-12-30.

Last synced from Notion on 2027-01-01.

Note, page/node can be used interchangeably. Each node in the B-Tree is a page and the values correspond to files.

## Page header

- page headers store key metadata about the page itself. This usually contains versioning information, offsets, # of cells, etc.
- magic numbers
  - these are sanity checks containing information about the page being accessed. They kind of act like checksums and can be compared against expected values to determine something. For example, determining if we are looking at a page, or the version of the page.
- sibling links
  - pointers between child nodes so that we don’t have to travel back to the parent to get to the sibling
  - merges become tricky, make sure the sibling pointers get reassigned correctly
- rightmost pointers can be stored in the header as well, they just point to the values greater than the last key present in the node. Act as that upper bound
  - this is where the +1s come from in key calculations

![Rightmost pointer diagram](assets/figure-09.png)

- Node High Key: a high key establishes an actual upper bound for the values and doesn’t use $+\infty$ to bound values greater than the last key

![Node high key diagram](assets/figure-10.png)

## Overflow pages

- instead of letting variable sized data take up the entirety of a node’s storage even if we haven’t hit the item limit, we can establish maximum’s for each item’s data
- When the size limit is reached, we can assign an overflow page and dump the rest of the data there
- what does high fanout imply?:
  - this means that there are a greater number of children for every node in the tree
  - more children —> less disk page reads to get to the data we need.
    - more children means we have a shallower tree

## Binary search in B-Trees

- array of items + searched key is received
  - positive number indicates position in array and confirms existence
  - negative number tells us it wasn’t present and gives us the insertion point, aka the index of the first element greater than the given key
    - if you take the absolute value of the negative result, it is the place where you can insert the new key to preserve sorted order
- because only the offsets preserve the sorted order (elements are stored in insertion order), we check the middle offset pointer and compare the key value it’s associated with to determine which half of the array is eliminated

## Breadcrumbs

breadcrumbs: we keep track of the nodes visited while traversing the B-Tree to reach the leaf node for insertion or deletion.

- most commonly kept in a stack, it makes it easy to follow merges and splits if they propagate all the way up to the root

## Load balancing per level

load balancing per level is a technique used to minimize actual splits and merges across multiple levels in the B-Tree

- instead of letting a node get completely full, we can distribute some of the elements to sibling nodes. This minimizes the number of multi-level splits and merges that need to occur and therefore disk accesses
- B\*-Trees share elements between sibling nodes until both are full and then we can split or merge
