# Ch 3: File Formats

Source: Alex Petrov, *Database Internals*. Imported from [DBMS in Notion](https://app.notion.com/p/DBMS-3fdad2d40a40801ea9dbf0d70b4a6768) on 2026-12-30.

Actual memory management operations, like `malloc` and `calloc` are not accessible for disk operations. We only have READ and WRITE. This calls into question how we will actually store information on disk in an efficient manner

binary encodings:

- keys and values can be stored on disk in their binary encoding

- THIS is why you must choose Endianness for the bytes stored on disk (little vs big)

- to actually write data to disk it needs to be *serialized:* converted to a sequence of interpretable bytes

- must be deserialized when retrieval occurs

- strings could be encoded with null terminator `'/0'`  or through Pascal String:

```c
String {
	size uint_16
	data byte[size]
}
```

- booleans can be represented in a byte, but that’s wasteful so usually each bit stores a different boolean 0 for unset 1 for set

Files are composed of pages, prefixed by a header and sometimes a trailer

![Chapter figure](assets/figure-06.png)

The image below represents files storage that is sequential with a fixed size for page headers, keys, and values. The problems with it are:

- you can only append to the right side without having to move everything over
- poor accommodation for variable sized keys/vals, as well as removed data

![Chapter figure](assets/figure-07.png)

The slotted approach can fix that. The general idea behind this section is the repetitive practice of having a header + pointers where headers store offset information that direct us to find information within the page. This allows dynamic insertion and removal of data.

![Chapter figure](assets/figure-08.png)

- out of order insertion
  - within a page you can insert actual data in whatever order as long as we keep a pointer list and know the logical order of the pointers. Data can be retrieved that way
- availability list
  - this list contains the offsets to freed up memory blocks within a page, so we actually don’t have to immediately delete something when it is removed, we can just mark it as deleted and we don’t have to do the shift right then
  - first fit
    - fit it into the first available space
  - best fit
    - choosing the location that creates the least remainder
- versioning
  - there are database system versions, some handle through file prefixes pgsql handles through a separate file which contains the version. You can also store the version directly in the index file header
- checksumming
  - checksum computed when the data is written to disk, and then computed again when re-reading. If there is a mismatch we know there was a crash
  - don’t store it in the file, store in pages, because it isn’t likely the entire file write is corrupted probably just a page. We don’t frequently access all the information from every file
