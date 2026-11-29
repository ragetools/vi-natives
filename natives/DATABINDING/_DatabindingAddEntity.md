---
ns: DATABINDING
confidence: rage.tools estimate low
---
## _DATABINDING_ADD_ENTITY

```c
// 0x60C8B2411C930723
Any _DATABINDING_ADD_ENTITY(Entity p0, int p1, Any p2, int p3);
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
 "rva": "0x044CCCF0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "DATABINDING::_DATABINDING_ADD_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct, entity, int) -> handle: 1444d0fc0 copies the struct (141acdb30), wraps the entity (142318f60), registers on DAT_149e249a0 with callback 1444d1070 (142319060), returns the new handle; one site passes 30570; name follows the earlier estimate"
}
```
