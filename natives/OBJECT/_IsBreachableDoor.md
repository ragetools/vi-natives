---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_BREACHABLE_DOOR

```c
// 0xFB6559CAAF4BB56B
BOOL _IS_BREACHABLE_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3A20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_BREACHABLE_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (door id 64-bit) -> bool: door record (flags +0x34 & 0x200040) == 0x40; shared.cs treats a door as passable when !_IS_LOCKED_DOOR || 0x5ABD || this, so the flag lets a locked door be got through; word guessed, IS_<adj>_DOOR order as 0x6412"
}
```
