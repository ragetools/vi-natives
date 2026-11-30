---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus
---
## _GET_DOORS_IN_GROUP

```c
// 0x19C74A0B460288D6
Any _GET_DOORS_IN_GROUP(Hash group);
```

## Parameters
* **group**:

## Return value

## Research
```json
{
 "rva": "0x03CD1C70",
 "calls": 57,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "143ce28b0 looks the hash up in map 0x147c228a8/b0 beside the door map and copies its 8-byte door ids into a new script array; scripts use it in place of a list of _GET_DOOR_FROM_HASH results and iterate it. | blind second reading: _GET_DOORS_IN_GROUP"
}
```
