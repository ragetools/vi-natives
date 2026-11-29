---
ns: PED
confidence: rage.tools estimate low
---
## _CLEAR_PED_PERSISTENT_DAMAGE_BY_ZONE

```c
// 0x778EAF02CB3EEEEB
void _CLEAR_PED_PERSISTENT_DAMAGE_BY_ZONE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BC82E0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_PED_PERSISTENT_DAMAGE_BY_ZONE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, zone) -> 145e8f4b0: component 14534c940 -> 14178f6b0(byte +0x10, zone, \"ALL\" 0x45835226, -1.0, mask 4), the call CLEAR_PED_DAMAGE_DECAL_BY_ZONE makes with mask -1; the else branch of 0xEDFA (estimated persistent ped state, 10 s) that also sets a one-hour timer; type 4 of the decals guessed"
}
```
