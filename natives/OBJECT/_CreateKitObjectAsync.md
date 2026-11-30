---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus
---
## _CREATE_KIT_OBJECT_ASYNC

```c
// 0x38DF8677F06E106C
Any _CREATE_KIT_OBJECT_ASYNC(int item, Vector3 coords, Vector3 rotation, BOOL p3, Any p4, int typeHandle);
```

## Parameters
* **item**:
* **coords**:
* **rotation**:
* **p3**:
* **p4**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x03E838F0",
 "calls": 13,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "(item, pos, rot, bool, i64, type handle) -> task handle; callee reaches the CREATE_OBJECT/CREATE_OBJECT_NO_OFFSET creator; scripts pass an item from 0x24F3F576C9731D15(&entity) after REQUEST_MODEL and await/poll IsCompleted | blind second reading: _CREATE_OBJECT_FROM_ITEM_ASYNC"
}
```
