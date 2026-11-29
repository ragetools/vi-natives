---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_LIST_VISIBLE

```c
// 0x17C0A88F751A05B8
void _SET_MISSION_HUD_LIST_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDB00",
 "calls": 66,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_LIST_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396a50 byte +0x19a, binding +0x118; set 0 right after the HUD list f_C8 is cleared (0x94A2), set 1 in another script when a list count is 0; meaning guessed"
}
```
