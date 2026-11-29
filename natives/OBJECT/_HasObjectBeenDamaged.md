---
ns: OBJECT
confidence: rage.tools estimate low
---
## _HAS_OBJECT_BEEN_DAMAGED

```c
// 0x025CAFF2ACF09065
BOOL _HAS_OBJECT_BEEN_DAMAGED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13F50",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_HAS_OBJECT_BEEN_DAMAGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object -> 144e3f9a0: component 0xa (144dd11e0) +0x305 bit 3; one caller treats it like GET_OBJECT_FRAGMENT_DAMAGE_HEALTH < 0.75, others require it false before acting; between HAS_OBJECT_BEEN_BROKEN and wave-3 _HAS_PROP_STORAGE"
}
```
