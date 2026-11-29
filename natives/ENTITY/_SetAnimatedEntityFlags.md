---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ANIMATED_ENTITY_FLAGS

```c
// 0xD03378EF82AED379
void _SET_ANIMATED_ENTITY_FLAGS(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12250",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ANIMATED_ENTITY_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, 64-bit flags) -> 143c28920: 14530f020 reads the entity 61-bit flag word, 141ff0af0 writes (flags & 0x1FFFFFFFFFFFFFFF) when different; scripts pass 0x200000000; name from the earlier estimate"
}
```
