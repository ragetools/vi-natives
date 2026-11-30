---
ns: HUD
aliases: ["_SET_MISSION_HUD_HEADER_VISIBLE"]
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_ITEM_BLINK

```c
// 0xE0C9334B1869D755
void _SET_MISSION_HUD_ITEM_BLINK(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CD5A0",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_ITEM_BLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool) -> 1444cf4e0 -> mission HUD DAT_149e24de0 setter 1422dea50 (only when +0x1bc==1 and owner +0x1b8==0) -> 142396950 writes byte +0x196 and notifies binding +0xf8; scripts mirror it in f_30 and clear it with the other HUD flags."
}
```
