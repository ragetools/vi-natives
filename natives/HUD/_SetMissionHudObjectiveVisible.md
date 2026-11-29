---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_MISSION_HUD_OBJECTIVE_VISIBLE

```c
// 0xCFD6BFD1A35A78BB
void _SET_MISSION_HUD_OBJECTIVE_VISIBLE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDBF0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_MISSION_HUD_OBJECTIVE_VISIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): gated setter -> FUN_142396ad0 byte +0x19c, binding +0x128; script mirror f_D8; meaning guessed"
}
```
