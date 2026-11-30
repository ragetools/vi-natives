---
ns: OBJECT
aliases: ["_SET_FISHING_LINE_DISABLED"]
confidence: rage.tools estimate low
---
## _SET_FISHING_ROD_LINE_DISABLED

```c
// 0x778A1EDA835E6355
void _SET_FISHING_ROD_LINE_DISABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F550",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_FISHING_ROD_LINE_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(rod object or ped, bool): weapon object (or ped's current weapon), extension 0xF8C4FCF4 (fishing rod, same as _SET_FISHING_BAIT) +0x28 bit 13 = bool; a cleanup calls it with 1 on two stored rods."
}
```
