---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_HAND_TO_HAND_COMBAT_TASK

```c
// 0x6652173C0D388D13
void _CLEAR_HAND_TO_HAND_COMBAT_TASK(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7AF0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_HAND_TO_HAND_COMBAT_TASK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> 144bee8a0: intelligence 144da10f0, when the active task list +0x352 (count +0x3b8, flag +0x3c1 bit 1) holds type 0x89, finds task 0x89 (141aadbe0) and calls 14469c420 on it; 0x759F reads the same task's melee move hash; sorts before 0x38CE and the CLEAR_INPUT one"
}
```
