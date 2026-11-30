---
ns: HUD
aliases: ["_SET_MISSION_HUD_ITEM_HAS_VALUE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_SUBTITLE_VISIBLE

```c
// 0x4A35BECC7F043BEC
void _SET_MISSION_HUD_ITEM_SUBTITLE_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD8C0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_SUBTITLE_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x198; every site passes (value given to 0x85F3 != 0), cleared with 0xE7D9(0) after a script timer stops; companion flag of the item detail"
}
```
