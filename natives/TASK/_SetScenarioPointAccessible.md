---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_SCENARIO_POINT_ACCESSIBLE

```c
// 0x553C103F196025BF
void _SET_SCENARIO_POINT_ACCESSIBLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044627F0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCENARIO_POINT_ACCESSIBLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scenario point, bool): 141930a50 finds the point in manager DAT_14ab5d000 and sets bit 25 of +0x50 to !bool; scripts call it with the same value right after _SET_SCENARIO_POINT_ACTIVE, which clears bit 11 of +0x70; bracket _SET_SCENARIO_GROUP_ENABLED_HASH.._SET_SCENARIO_POINT_ACTIVE"
}
```
