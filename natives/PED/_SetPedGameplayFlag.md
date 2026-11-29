---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_GAMEPLAY_FLAG

```c
// 0x1EA21DD31BB8EA95
void _SET_PED_GAMEPLAY_FLAG(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BD8E60",
 "calls": 153,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_GAMEPLAY_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, flag, bool, bool): FUN_140c03e50 sets or clears a bit in the bitset +0x2f0 of component FUN_144eda820, second bool picks the word; the only flag-shaped list name in SET_PED_FLEE_ATTRIBUTES..SET_PED_GRAVITY is RDR2 SET_PED_GRAPPLE_FLAG, which the call sites (flag 3 around vehicles) do not support; unsettled"
}
```
