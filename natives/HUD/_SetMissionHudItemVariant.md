---
ns: HUD
aliases: ["_SET_MISSION_HUD_ITEM_STYLE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_MISSION_HUD_ITEM_VARIANT

```c
// 0x47BEEDF1889C9B01
void _SET_MISSION_HUD_ITEM_VARIANT(int variant);
```

## Parameters
* **variant**:

## Research
```json
{
 "rva": "0x044CDA60",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes int +0x184; scripts pass (flag ? 2 : 0) right after the item texture and before 0xE7D9(1); a style/variant enum, guessed | third blind reading agrees: _SET_MISSION_HUD_ITEM_TYPE"
}
```
