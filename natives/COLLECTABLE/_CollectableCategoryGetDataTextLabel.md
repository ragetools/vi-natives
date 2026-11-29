---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_CATEGORY_GET_DATA_TEXT_LABEL

```c
// 0xE1799D7D31B0497C
BOOL _COLLECTABLE_CATEGORY_GET_DATA_TEXT_LABEL(int p0, int p1, int p2, Any* p3);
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
 "rva": "0x03CCEA40",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_CATEGORY_GET_DATA_TEXT_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (cat, sub, attribute, &u32) -> found: attribute vfunc +0x48; shared.cs func_1A9123 (item twin 0x6B68) wraps the value in a 4-byte struct and treats 0 as missing; type is a guess between INT and VECTOR"
}
```
