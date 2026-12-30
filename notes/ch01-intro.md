# Ch 1: Intro

Source: Alex Petrov, *Database Internals*. Imported from [DBMS in Notion](https://app.notion.com/p/DBMS-3fdad2d40a40801ea9dbf0d70b4a6768) on 2026-12-30.

![Chapter figure](assets/figure-01.png)

remote execution entails writing and reading data to other nodes (databases) in the cluster, which includes replication.

## Main memory DB vs. Disk based DBMS:

1. main memory (or in-memory) systems work by storing data primarily in memory, while using disk space for recovery or logging
   1. tradeoff: not durable, data is lost when power is gone
2. Disk based uses disk space first, and memory is used mostly for temporary storage or caching disk contents
   1. tradeoff: much slower to access disk.
   2. not as abstracted away as code that works with memory (harder to write)

in-memory DBs often have a **backup-copy** stored on disk:

- updates are applied in batches asynchronously to prevent too many I/O operations

- the db holds a snapshot after logs are relayed to disk so that previous log contents can be discarded.

- this is what is used to restore db state on startup or after a crash

Disk is harder to work with than memory. It is more complicated to deal with addressing, memory management, etc. than to just store something in memory. What this means:

- disk based DBs often have some sort of wide/short tree structure in disk with pointers from memory.

- In-memory DBs often have more flexibility for what kinds of data structures they can use to store information

Disk Based DBs make sense when you have a large amount of data that is not useful to keep in RAM.

- these DBs can still use memory to cache pages and store them in the buffer so requests can still be served fast

- a cache miss might prompt an SSD (solid-state-drive) read though which is much slower

- these DBs also usually have a stronger durability guarantee

In memory DBs provide reliably low-latency access to data that doesn’t really require a lot of disk space.

- the use of hashmaps or pointers or other kinds of data structures can make access super speedy
- a server interruption can mess with durability, and prevent disk writes that maintain the logs

## Row vs. Column:

![Chapter figure](assets/figure-02.png)

- MySQL and PostgreSQL are both row oriented
  - MonetDB and C-Store are column oriented

  Row oriented structures are better for **access patterns** that request many fields from the same record (i.e. getting a student’s name, id, and class list) because they are stored contiguously.

  Column oriented structures are better for access patterns that compute complex aggregates or span across many records (i.e. requesting all student ids, or the avg of student’s grades in the school)

  wide column stores are kind of like JSON, i feel like the diagram says it all:

  ![Chapter figure](assets/figure-03.png)

  - tx corresponds to a timestamp

  - in this case the sort of key is the backwards url of a website

  - in actual physical storage this data would likely be stored differently, probably by column-family (anchor, contents)

## Index + data files:

Specific page organization > the file hierarchy you see on your laptop:

1. storage efficiency
2. access/update efficiency

indexes can be thought of as an auxiliary data structure that store information about where data is located, without scanning the entire table on every access.

specific data files:

- heap files

  - not like the data structure, this just corresponds to an unordered data

  - stored wherever there is space, but the actual data file contain the actual information being searched for

- hash files
  - hash function chooses which bucket a record needs to be stored in
- index files
  - the index itself contains the data being searched for

direct vs indirect:

- direct: key points to location in page where the data (in the data file) can be found
- indirect: contains ID that can be used to search for the exact data

  Accessing things indirectly (via primary key index) or through file offset (direct, location in data file) tradeoffs:

  - Direct = less disk reads, you know exactly what to select, but it comes with the cost of updating pointers (the offsets) to the data in the data files
  - Indirect = added cost to the read path, but no updating required

clustered vs. unclustered:

- clustered: organized by the index key itself
- unclustered: not that

primary vs secondary:

- primary: index contains the actual id value that corresponds to the data (as in a unique identifier)
- secondary: index contains non-unique identifiers that aren’t necessarily NOT in common with other records

as far as actually reaching the data:

1. you can have primary and secondary indexes reference the data pages directly
   1. this requires updating all of the pointers every time a record moves
2. or the secondary can reference the primary and the primary references the data pages
   1. this might increase the read path

![Chapter figure](assets/figure-04.png)

other variables for the DBMS:

- buffering

1. can determine if the DB has a certain amount of memory that is filled before spilling to disk

- mutability

1. whether or not we update files and write data within the file in the same location
2. immutable means append-only

- ordering

1. whether or not we store data records according to key order in the disk pages
