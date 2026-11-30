---
ns: MISC
confidence: rage.tools exe-ghidra-consensus
---
## _GET_TABLE_INDEX_OF_HASH

```c
// 0x78C1E91A6EC215A7
int _GET_TABLE_INDEX_OF_HASH(Hash p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F4B0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash)->int16 index by binary search of the sorted (hash,index) table 147bd5a28 (count 147bd5a30, next to the estate tables), -1 if absent; one call boxes it into a script type; table meaning unknown | blind second reading: _GET_TABLE_INDEX_FROM_HASH"
}
```
