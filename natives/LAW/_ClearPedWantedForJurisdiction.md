---
ns: LAW
confidence: rage.tools estimate low
---
## _CLEAR_PED_WANTED_FOR_JURISDICTION

```c
// 0x0E31A388B1913533
void _CLEAR_PED_WANTED_FOR_JURISDICTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E831F0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_CLEAR_PED_WANTED_FOR_JURISDICTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CPed, hash or 0): FUN_143eb86d0 takes the law component FUN_1420a0320, replaces 0 by the default jurisdiction +0xcc00 and calls FUN_142dc4890(component, hash); scripts use it with REPORT_CRIME / CLEAR_PLAYER_WANTED_LEVEL; what 142dc4890 clears is unread"
}
```
