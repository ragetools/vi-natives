---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_PROGRESS_VISIBLE

```c
// 0x5CDF5DE5F3CFF660
void _SET_MISSION_HUD_PROGRESS_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDE80",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_PROGRESS_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396540 byte +0x18e, binding +0x80; script mirror f_AE, toggled with 0x0FEB (timer) and 0x9C03; meaning guessed"
}
```
