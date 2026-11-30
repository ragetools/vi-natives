---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_IDLE_DECISION_OVERRIDE

```c
// 0x38CE207FD2689242
void _CLEAR_IDLE_DECISION_OVERRIDE(Ped p0);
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
 "estimate_evidence": "(ped): decision/event component (ECS slot 0x1A) int +0xD98 = 0; called after SET_BLOCKING_OF_NON_TEMPORARY_EVENTS resets and collision restores at scene ends"
}
```
