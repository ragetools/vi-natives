---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_AVOIDANCE_FLAGS_ON_ENTITY

```c
// 0x112DDA7969E67998
void _SET_AVOIDANCE_FLAGS_ON_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12310",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_AVOIDANCE_FLAGS_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, flags) -> 143c28810: 14003d080 reads a 23-bit flag word, 141fefa80 writes (flags & 0x7FFFFF) when different; scripts pass 64, 16384, 16448; name from the earlier estimate"
}
```
