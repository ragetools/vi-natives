---
ns: OBJECT
confidence: rage.tools exe-behaviour-medium
---
## _GET_OBJECT_EFFECT_PARAM_FLOAT

```c
// 0x0BA017E7BE1AA375
BOOL _GET_OBJECT_EFFECT_PARAM_FLOAT(Entity p0, int p1, int p2, Any* p3);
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
 "rva": "0x04C13780",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(entity, group hash, name hash, float*) -> bool: drawable component 144d9fa40, slot through the render-buffer index DAT_14abc3b18 (6 bytes, 0x1E none) -> 144efd710(slot+0xa8, (group<<32)|name, out); getter twin of wave-4 _SET_OBJECT_EFFECT_PARAM_BOOL (144f7bd40 on the same slot); callers test out <= 0 or >= 0.1; between GET_NETWORK_TIME and GET_OBJECT_FRAGMENT_DAMAGE_HEALTH"
}
```
