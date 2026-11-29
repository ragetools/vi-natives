---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_IS_PED_CARRY_TASK_ACTIVE

```c
// 0xC422CF44DBFC497F
BOOL _GET_IS_PED_CARRY_TASK_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0B1F0",
 "calls": 199,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_IS_PED_CARRY_TASK_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: same tightened bracket (..GET_IS_PREDATOR, four unnamed after it); FUN_144fc0770(component, 1) state check on the carry component; unsettled"
}
```
