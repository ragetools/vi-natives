---
ns: TASK
confidence: rage.tools exe-ghidra-consensus-3
---
## _DISABLE_PED_ITEM_INTERACTION

```c
// 0x4EDCD7C29AFBD6F0
BOOL _DISABLE_PED_ITEM_INTERACTION(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Return value

## Research
```json
{
 "rva": "0x044BDA50",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "ped item interaction lookup (shared with DOES_TEXT_BLOCK_EXIST group), sets or clears bit 0x200000000000 at +0x530, returns true if the interaction exists; motelwakeup calls (player,0) near config flag 843 | third blind reading agrees: _DISABLE_PED_ITEM_INTERACTION"
}
```
