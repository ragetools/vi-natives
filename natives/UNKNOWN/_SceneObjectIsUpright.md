---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _SCENE_OBJECT_IS_UPRIGHT

```c
// 0x54AFC416209EDBEC
BOOL _SCENE_OBJECT_IS_UPRIGHT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04461970",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "UNKNOWN::_SCENE_OBJECT_IS_UPRIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object) -> bool: same subtype-0xe CObject resolver, component via +0x9c (1453c0100), returns bit 5 of byte +0x2a2; discoverables, with physics and velocity natives; meaning of the bit is a guess"
}
```
