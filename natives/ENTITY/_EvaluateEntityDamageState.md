---
ns: ENTITY
confidence: rage.tools estimate low
---
## _EVALUATE_ENTITY_DAMAGE_STATE

```c
// 0x8F48D5374B35B565
int _EVALUATE_ENTITY_DAMAGE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08070",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_EVALUATE_ENTITY_DAMAGE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> int: component 1451e6790 int +0x90; that component is the damage tracker (its +0x10 object holds the damage history +0x370 that CLEAR_ENTITY_LAST_DAMAGE_ENTITY clears, see D13F); scripts test values 3, 4, 5; model estimate kept, bracket END_PETROL.._EVENT_CHECK forces E"
}
```
