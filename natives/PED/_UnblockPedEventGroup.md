---
ns: PED
confidence: rage.tools exe-ghidra-medium
---
## _UNBLOCK_PED_EVENT_GROUP

```c
// 0x79532B92071E7FE2
void _UNBLOCK_PED_EVENT_GROUP(Ped p0, int groupMask);
```

## Parameters
* **p0**:
* **groupMask**:

## Research
```json
{
 "rva": "0x04BDC7C0",
 "calls": 159,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_142cfafc0 walks the event type registry and clears bit[type] in the ped's mask +0x5ac for every type whose category matches the mask: the exact inverse of 0x485D (_SUPPRESS_PED_EVENT_GROUP).",
 "estimate": "PED::_UNBLOCK_PED_EVENT_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, mask): FUN_142cfafc0 clears the bits 485D sets for the types in the category mask; sits after _TRY_TO_CLAIM_PERSCHAR_OWNERSHIP and before F2BC (UNREGISTER_) and _UNRESERVE_AMBIENT_PEDS, which rules out UNSUPPRESS; the verb UNBLOCK is still a choice"
}
```
