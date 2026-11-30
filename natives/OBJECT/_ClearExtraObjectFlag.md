---
ns: OBJECT
aliases: ["_CLEAR_ENTITY_SCRIPT_FLAG"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_EXTRA_OBJECT_FLAG

```c
// 0x93AB182059BE0264
BOOL _CLEAR_EXTRA_OBJECT_FLAG(Object p0, int flag);
```

## Parameters
* **p0**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x03CCE210",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "143cea890 resolves the object, then 1436e44f0 on manager 0x1492e0490 clears bit n of the entity's multiword mask and drops the entry when zero; returns whether the entity resolved. Scripts pass _GET_OBJECT_FROM_DOOR_HASH(...), 1. | blind second reading: _CLEAR_EXTRA_OBJECT_ENTRY"
}
```
