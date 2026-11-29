---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_MENU_SELECTION

```c
// 0x5759F88045FD963B
void _SET_MISSION_HUD_MENU_SELECTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDB50",
 "calls": 17,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_MENU_SELECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int): FUN_1444cf2a0 -> FUN_1423ae860 on a different object (DAT_149e24df0 via FUN_1422d33e0): stores int +0 and posts a change through DAT_149e24da8 (FUN_141517f60); scripts pass type_CDE7156C4A6ACE7D.Method_5(list, index) next to 0xBAD6704308D2C74C() and 0x21A883569B05C95E(Method_6); meaning guessed"
}
```
