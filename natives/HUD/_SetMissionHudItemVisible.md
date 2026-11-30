---
ns: HUD
confidence: rage.tools exe-ghidra-medium
---
## _SET_MISSION_HUD_ITEM_VISIBLE

```c
// 0xE7D98FE45D1F8AA9
void _SET_MISSION_HUD_ITEM_VISIBLE(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x044CDAB0",
 "calls": 15,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x197; set 1 after the item texture/variant are filled, 0 on HUD reset with the other tracker flags; a getter reads the same byte",
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396600 byte +0x18f, binding +0x98; set 1 after 0xF485/0x47BE in the same item block, 0 on HUD reset; getter 0x2500C6A2BC6DF401 (1422de8a0) reads this byte; meaning guessed"
}
```
