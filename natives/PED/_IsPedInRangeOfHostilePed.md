---
ns: PED
aliases: ["_IS_PED_IN_POINT"]
confidence: rage.tools exe-ghidra-medium
---
## _IS_PED_IN_RANGE_OF_HOSTILE_PED

```c
// 0xAF04EE80F87F8954
BOOL _IS_PED_IN_RANGE_OF_HOSTILE_PED(Ped p0, Vector3 p1, float p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BD0C70",
 "calls": 6,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "gathers peds within radius of coords (GetClosestPed query), skips the ped itself and dying/dead ones, true if any passes the hostility test IS_ANY_HOSTILE_PED_NEAR_POINT also uses (FUN_140cad790); not an in-point test; IN_R sorts after IN_PARACHUTE, before INTIMIDATED"
}
```
