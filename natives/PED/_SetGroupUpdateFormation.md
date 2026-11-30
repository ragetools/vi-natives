---
ns: PED
confidence: rage.tools estimate low
---
## _SET_GROUP_UPDATE_FORMATION

```c
// 0x851C5AEB9521BC54
void _SET_GROUP_UPDATE_FORMATION(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD7100",
 "calls": 48,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SET_GROUP_UPDATE_FORMATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the group; if its state +0x1260 is 6 or 7 sets bit 0x10 of +0x12E9; called right after _CREATE_PED_GROUP_WITH_FORMATION or after adding members."
}
```
