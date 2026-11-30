---
ns: PED
aliases: ["GET_PED_CROUCH_MOVEMENT", "_GET_PED_CURRENT_CAR_SEAT_INDEX"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_CURRENT_FORMATION_INDEX

```c
// 0x294D59B6750719B8
int _GET_PED_CURRENT_FORMATION_INDEX(Entity leader, Ped p1);
```

## Parameters
* **leader**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCC1B0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Resolves arg0's group (shared with GET_GROUP_SIZE/_GET_GROUP_FORMATION), finds ped's member slot (<=0x13, leader 0x12) and maps it through the formation object (+0x1250/+0x478 vtable+0x10); -1 if absent; script compares the result with an index. | third blind reading agrees: _GET_PED_CURRENT_FORMATION_POSITION",
 "scripthook_vi_guess": "GET_PED_CROUCH_MOVEMENT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
