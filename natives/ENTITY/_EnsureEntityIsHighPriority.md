---
ns: ENTITY
confidence: rage.tools estimate low
---
## _ENSURE_ENTITY_IS_HIGH_PRIORITY

```c
// 0x7CD027BC15860A21
void _ENSURE_ENTITY_IS_HIGH_PRIORITY(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C08000",
 "calls": 189,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_ENSURE_ENTITY_IS_HIGH_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "entity component 0x1d (created on demand via 14052a0c0): byte +0x28 bit0 = toggle, bit1 = !p2; 140613c50 reports importance 3 when set; scripts set (ped,1,1) for key mission entities and (ped,0,0) in cleanup"
}
```
