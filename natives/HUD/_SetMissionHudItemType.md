---
ns: HUD
confidence: rage.tools exe-ghidra-consensus
---
## _SET_MISSION_HUD_ITEM_TYPE

```c
// 0x496DE455D1CA1F5A
void _SET_MISSION_HUD_ITEM_TYPE(int type);
```

## Parameters
* **type**:

## Research
```json
{
 "rva": "0x044CDA10",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x18c; set 0 at the end of the item block (after texture/variant/visible/detail); exact meaning guessed | blind second reading: _SET_MISSION_HUD_ITEM_UNIT"
}
```
