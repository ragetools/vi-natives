---
ns: TASK
confidence: rage.tools estimate low
---
## TRANSITION_SCENARIO_TO_CONDITIONAL_ANIM

```c
// 0x03029916C19AE4B1
int TRANSITION_SCENARIO_TO_CONDITIONAL_ANIM(Entity p0, Any p1, Any* p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04A965A0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "TASK::TRANSITION_SCENARIO_TO_CONDITIONAL_ANIM",
 "estimate_confidence": "low",
 "estimate_evidence": "demoted 2026-11-29: the handler takes a System.Guid (2 cells), a pointer, a value and two bools and calls the Guid-map routine 141b9b970; it sits in a TRY_* run after the TRIGGER_ handlers, where TRANSITION_ cannot sort"
}
```
