---
ns: ENTITY
aliases: ["_UPDATE_CARRIABLE_ATTACH_POINT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _UNSET_CARRIABLE_ATTACH_POINT

```c
// 0x242E33FEE038FB77
void _UNSET_CARRIABLE_ATTACH_POINT(Entity p0, Hash attachPoint);
```

## Parameters
* **p0**:
* **attachPoint**:

## Research
```json
{
 "rva": "0x03C17CE0",
 "calls": 18,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "143c21d20: carriable component (shared with _SET_ENTITY_FULLY_LOOTED) zeroes whichever of slots +0x948/+0x960/+0x978 holds the hash, else queues a request; scripts clear human_duffle_back/left_hand/right_hand. | adjudicated (A)"
}
```
