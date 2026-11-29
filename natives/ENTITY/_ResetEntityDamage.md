---
ns: ENTITY
confidence: rage.tools estimate low
---
## _RESET_ENTITY_DAMAGE

```c
// 0x522F748218065DE1
void _RESET_ENTITY_DAMAGE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11D80",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "ENTITY::_RESET_ENTITY_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> 143c28b90: ped (type 3) -> 142b84390(ped); other non-vehicle types -> component 140fe30c0 +0x10 -> 141a44990(x, 1402ba570(entity)); name from the earlier estimate, unverified"
}
```
