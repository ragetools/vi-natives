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
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396440 writes byte +0x192; shared.cs sets it 1 when the HUD object's first list (f_10) gets its first entry, right after the HUD is acquired (0x97EE) and registered (0xA6F1 with 0xE121798B); meaning guessed"
}
```
