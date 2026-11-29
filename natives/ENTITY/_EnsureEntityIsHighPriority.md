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
 "estimate_evidence": "confidence:low: unchanged: component 0x1d byte +0x28 bit0 = enable, bit1 = !b; FUN_140613c50 reports importance 3 when set; no reader of what the importance drives found"
}
```
