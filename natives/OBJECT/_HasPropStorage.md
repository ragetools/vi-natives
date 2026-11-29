---
ns: OBJECT
confidence: rage.tools estimate low
---
## _HAS_PROP_STORAGE

```c
// 0x99AA091336E23A77
BOOL _HAS_PROP_STORAGE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13FB0",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_HAS_PROP_STORAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: entity (FUN_140350170) -> component 140d23460 != 0; gates 0x4CE7 (array of the component's entities) at call sites; must sort between HAS_OBJECT_BEEN_BROKEN and IS_COMMERCE_DATA_FETCH_IN_PROGRESS, so HAS_ or IS_A/IS_B"
}
```
