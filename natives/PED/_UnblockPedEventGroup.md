---
ns: PED
confidence: rage.tools estimate low
---
## _UNBLOCK_PED_EVENT_GROUP

```c
// 0x79532B92071E7FE2
void _UNBLOCK_PED_EVENT_GROUP(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDC7C0",
 "calls": 159,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_UNBLOCK_PED_EVENT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, mask): FUN_142cfafc0 clears the bits 485D sets for the types in the category mask; sits after _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP and before F2BC (UNREGISTER_) and _UNRESERVE_AMBIENT_PEDS, which rules out UNSUPPRESS; the verb UNBLOCK is still a choice"
}
```
