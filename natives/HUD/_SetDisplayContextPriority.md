---
ns: HUD
confidence: rage.tools estimate low
---
## _SET_DISPLAY_CONTEXT_PRIORITY

```c
// 0x9477CE7F7543E254
void _SET_DISPLAY_CONTEXT_PRIORITY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2C50",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_DISPLAY_CONTEXT_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> FUN_1444ef080: DAT_149e24da0 vfunc +0x70(int) (a UI object beside the data-binding registry DAT_149e24db0); shared.cs calls it after storing a struct with seconds (p2/1000); meaning a guess"
}
```
