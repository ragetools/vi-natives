---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PRIMARY_LIST_B_VISIBLE

```c
// 0x3762FC4AB11922A4
void _SET_MISSION_HUD_PRIMARY_LIST_B_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDE30",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PRIMARY_LIST_B_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "gated mission-HUD model setter on DAT_149e24de0 (only when +0x1bc==1 and +0x1b8==0), writes byte +0x19b; shared.cs sets it 1 when the second list (f_18) is empty before its first entry; twin of 0xA863"
}
```
