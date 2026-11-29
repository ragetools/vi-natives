---
ns: ENTITY
confidence: rage.tools estimate low
---
## _UPDATE_PALETTE_ON_ENTITY

```c
// 0x8322B5196D98C143
int _UPDATE_PALETTE_ON_ENTITY(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C17F90",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_UPDATE_PALETTE_ON_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot, raw value) -> 1426175a0 -> 141a01960 (B385's writer without the preset table); always returns 1; one call (the caller returns 0 for -1 before calling)"
}
```
