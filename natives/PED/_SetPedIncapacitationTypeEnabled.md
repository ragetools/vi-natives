---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_INCAPACITATION_TYPE_ENABLED

```c
// 0xEA8C9C6AE5A5C392
void _SET_PED_INCAPACITATION_TYPE_ENABLED(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD9260",
 "calls": 196,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_INCAPACITATION_TYPE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, type, bool): FUN_144be0ed0 finds entry type in the same component-0x15 +0x68 set (FUN_141a596c0 -> FUN_1453e9f20) and packs the inverted bool into +0x3c; not RDR2 SET_PED_INCAPACITATION_FLAGS, whose behaviour (a mask OR / AND-NOT at +0x218 of the same component) is what the out-of-order 0x307E45B8298490C4 handler does"
}
```
