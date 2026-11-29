---
ns: OBJECT
confidence: rage.tools estimate low
---
## _INIT_OBJECT_PHYSICS

```c
// 0x47A38E27535068A9
BOOL _INIT_OBJECT_PHYSICS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C140D0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_INIT_OBJECT_PHYSICS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object -> 145e907e0 -> 1412160d0(obj, 1, 1): checks component 1450449c0, may create components (140ae0b10, 140e13ed0) and returns whether it is ready; callers test that a handle is set and this is true before using its coords; between wave-3 _HIDE_OBJECT and 0xE2EB; noun a guess"
}
```
