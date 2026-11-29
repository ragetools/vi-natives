---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_IDLE_DECISION_OVERRIDE

```c
// 0x38CE207FD2689242
void _CLEAR_IDLE_DECISION_OVERRIDE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7B60",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_IDLE_DECISION_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144bee870: decision maker component 144fdf400 int +0xd98 = 0; called beside SET_PED_KEEP_TASK and TASK_USE_SCENARIO_POINT; field unread; must sort in CLEAR_HAND_..CLEAR_INPUT"
}
```
