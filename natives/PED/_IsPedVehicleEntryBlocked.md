---
ns: PED
confidence: rage.tools estimate low
---
## _IS_PED_VEHICLE_ENTRY_BLOCKED

```c
// 0x2F6EB4591092CCC0
BOOL _IS_PED_VEHICLE_ENTRY_BLOCKED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF64F0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_VEHICLE_ENTRY_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: checks the ped's two FUN_140669080 entries for type 4, then intelligence (FUN_144dd7540), move-blend +0x1EB0 (+0x100 == 0x407CE5EF) and FUN_1410976a0; meaning unread; bracket IS_PED_TRYING_TO_ENTER_A_LOCKED_VEHICLE < x < IS_RADIO_RETUNING"
}
```
