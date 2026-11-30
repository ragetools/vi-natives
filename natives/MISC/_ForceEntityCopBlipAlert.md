---
ns: MISC
confidence: rage.tools estimate low
---
## _FORCE_ENTITY_COP_BLIP_ALERT

```c
// 0x1B2FD25990E7ED74
void _FORCE_ENTITY_COP_BLIP_ALERT(Any p0, Any p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E846A0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_FORCE_ENTITY_COP_BLIP_ALERT",
 "estimate_confidence": "low",
 "estimate_evidence": "Empty stub in retail (takes the lock, reads nothing). Script calls (entity,1) when the cop-blip state is 2, (entity,0) by default, paired with D738 for state 1."
}
```
