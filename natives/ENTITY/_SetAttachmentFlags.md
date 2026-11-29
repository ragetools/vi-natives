---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ATTACHMENT_FLAGS

```c
// 0x58B21C715DBFC527
void _SET_ATTACHMENT_FLAGS(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C122B0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ATTACHMENT_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, 64-bit flags) -> 143c28890: 144fa4df0 reads a 60-bit flag word, 142ff2300 writes (flags & 0x0FFFFFFFFFFFFFFF) when different; scripts pass 0x800000000 and 0x440380; name from the earlier estimate"
}
```
