---
ns: VEHICLE
aliases: ["GET_VEHICLE_ARCHETYPE_FROM_INDEX"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_VEHICLE_ARCHETYPE_FROM_INDEX

```c
// 0x5339989DC27B1523
Any _GET_VEHICLE_ARCHETYPE_FROM_INDEX(int index);
```

## Parameters
* **index**:

## Return value

## Research
```json
{
 "rva": "0x04A86020",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Walks pool DAT_14a4b9c40 skipping free slots and returns 64-bit field +0x60 of the index-th used entry (0 past count). Only a native.cs wrapper beside GET_VEHICLE_CLASS_FROM_NAME; noun guessed. | blind second reading: _GET_VEHICLE_ARCHETYPE_NAME_BY_INDEX"
}
```
