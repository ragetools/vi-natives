---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_SHOW_MINIMAP_OVERRIDE

```c
// 0xA1EA197B49682366
void _SET_SHOW_MINIMAP_OVERRIDE(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C3CF0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_SHOW_MINIMAP_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_1444ed850: minimap manager (FUN_14178a960) byte +0x488 = bool; scripts clear it beside _SET_PED_BLACKBOARD_BOOL resets; meaning a guess"
}
```
