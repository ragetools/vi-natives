---
ns: MAP
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_OBJECTIVE_BLIP_ACTIVE

```c
// 0x08D576189DCC9F68
BOOL _SET_OBJECTIVE_BLIP_ACTIVE(int blip, BOOL toggle);
```

## Parameters
* **blip**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x044C3790",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "FUN_1444edd50: finds blip by id (type 0x10), its modifier record byte +0x33 = bool, +0x37 = 1 dirty; returns found; called with 0 right after BLIP_ADD_FOR_ENTITY; sibling of 0xB4FE (+0x31) | third blind reading agrees: _SET_OBJECTIVE_BLIP_ACTIVE"
}
```
