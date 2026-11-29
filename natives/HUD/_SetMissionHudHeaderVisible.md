---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_HEADER_VISIBLE

```c
// 0xE0C9334B1869D755
void _SET_MISSION_HUD_HEADER_VISIBLE(BOOL p0);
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
 "estimate": "HUD::_SET_MISSION_HUD_HEADER_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): FUN_1444cf4e0 -> DAT_149e24de0 setter 1422dea50 (only when +0x1bc==1 and owner +0x1b8==0) -> FUN_142396950 writes byte +0x196 of the HUD data source and notifies binding +0xf8; scripts mirror it in their HUD object f_30 and set 1 right after formatting text into f_38; field meaning from script use only"
}
```
