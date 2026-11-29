---
ns: PED
confidence: rage.tools estimate low
---
## _GET_PED_HEALTH_COMPONENT_VALUE

```c
// 0x69E888B9B88DD7CB
float _GET_PED_HEALTH_COMPONENT_VALUE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCCBA0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_GET_PED_HEALTH_COMPONENT_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, index) -> float: FUN_14062dba0 / FUN_1453e9f20(index) returns an obfuscated (xor-rotated) value times a scale, min a max, -1 when absent; script: GET_ENTITY_HEALTH - this(ped, 0); sorts _GET_PED_HAS_SIMPLE_PLAYER_MEMORY_CHANGED < it < _GET_PED_HEALTH_STATE"
}
```
