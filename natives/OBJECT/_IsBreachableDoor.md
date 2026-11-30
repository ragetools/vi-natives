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
 "estimate_evidence": "Door record (140686700) flags+0x34 & 0x200040 == 0x40; shared.cs treats a door as passable when !_IS_LOCKED_DOOR || 0x5ABD(door) || this(door), so the flag lets a locked door be got through; adjective guessed"
}
```
