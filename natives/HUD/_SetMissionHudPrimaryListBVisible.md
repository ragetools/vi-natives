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
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396480 writes byte +0x193; shared.cs sets it 1 when the second list (f_18) gets its first entry, the twin of 0xA863; meaning guessed"
}
```
