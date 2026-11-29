---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _REQUEST_RAGDOLL_FOR_PED

```c
// 0x54B629567F80CD9A
BOOL _REQUEST_RAGDOLL_FOR_PED(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BD49E0",
 "calls": 130,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, struct*) -> bool: FUN_144be4600 switches on struct f_0 and builds a 0x158 request for the ped; new: the type hashes resolve through the text table to 0xDD91088F \"Explosion\", 0x4349E22B \"relax\", 0xE7A8CDF1 \"script\" (the natural-motion behaviours explosion, relax, script control), f_4/f_8 are min/max ms (3000/4000), and callers follow with EXPLODE_VEHICLE, APPLY_FORCE_TO_ENTITY_CENTER_OF_MASS "
}
```
