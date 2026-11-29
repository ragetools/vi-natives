---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_OBJECT_EFFECT_PARAM_INT

```c
// 0x04D5B3652DDC5779
BOOL _GET_OBJECT_EFFECT_PARAM_INT(Entity p0, int p1, int p2, Any* p3);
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
 "rva": "0x04C137F0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_OBJECT_EFFECT_PARAM_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, group hash, name hash, int*) -> bool: same slot lookup as 0x0BA0 but 1406e9bc0 (the non-float reader); the caller seeds GET_GAME_TIMER into the out value when it reads 0; must sort after 0x0BA0 (FLOAT < INT; BOOL would break the order)"
}
```
