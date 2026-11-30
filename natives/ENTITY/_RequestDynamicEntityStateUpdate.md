---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REQUEST_DYNAMIC_ENTITY_STATE_UPDATE

```c
// 0x78CF3C612952D30F
void _REQUEST_DYNAMIC_ENTITY_STATE_UPDATE(Entity p0, BOOL p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04C163C0",
 "calls": 126,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "ENTITY::_REQUEST_DYNAMIC_ENTITY_STATE_UPDATE",
 "estimate_confidence": "low",
 "estimate_evidence": "On the entity's dynamic component: sets +0x298 bit 3, flags 0x20/0x40 of +0x2b8 from the two bools, re-evaluates and activates (bit 2), the third bool applies at once; always called (e,0,0,0) right after 0x3C83(e, stateHash)."
}
```
