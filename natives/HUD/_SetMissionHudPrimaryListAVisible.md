---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PRIMARY_LIST_A_VISIBLE

```c
// 0xA863083947C9A379
void _SET_MISSION_HUD_PRIMARY_LIST_A_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDDE0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PRIMARY_LIST_A_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x19a; shared.cs sets it 1 when the HUD object's first list (f_10) is empty before appending its first entry; twin of 0x3762"
}
```
