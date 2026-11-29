---
ns: MISC
confidence: rage.tools estimate low
---
## _EVALUATE_CONDITION

```c
// 0x0278580BE56C28AC
int _EVALUATE_CONDITION(unsigned int p0, Entity p1, Entity p2, Entity p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E931A0",
 "calls": 25,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "MISC::_EVALUATE_CONDITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, entity, entity, entity) -> int: FUN_145b91c60 resolves the three entities (CPed FUN_14526e340, else generic FUN_140350170) and FUN_141da5d80 builds an evaluator (FUN_141152fa0, vtable 0x1463b8128), runs it (FUN_145b64e10) and returns its +0xb0 result; copscatter compares two results to keep the higher; between DEACTIVATE_INTERIOR_ENTITY_SET and GET_CURRENT_LANGUAGE"
}
```
