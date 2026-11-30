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
 "estimate_evidence": "Looks up the scenario point in manager 0x14ab5d000 and stores !toggle in bit 25 of +0x50; scripts pass 0 on newly created points and right beside _SET_SCENARIO_POINT_ACTIVE(point, 0); noun guessed"
}
```
