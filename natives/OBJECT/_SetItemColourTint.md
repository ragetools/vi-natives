---
ns: OBJECT
aliases: ["_SET_INTERACTION_VARIANT"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _SET_ITEM_COLOUR_TINT

```c
// 0x95D7E0D259589299
void _SET_ITEM_COLOUR_TINT(Object p0, Hash tintHash);
```

## Parameters
* **p0**:
* **tintHash**:

## Research
```json
{
 "rva": "0x044C3450",
 "calls": 79,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Object component 0x22 +0x300 = hash (created when missing); for objects resolves it in item table +0xc80 and writes the tint index into +0xb4 and the drawable via GET_OBJECT_TINT_INDEX's helper; 79 calls | adjudicated (A)"
}
```
