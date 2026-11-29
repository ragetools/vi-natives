---
ns: PED
confidence: rage.tools estimate low
---
## _SET_ESCALATION_LEVEL_FOR_PED

```c
// 0x42048AA32DF5BD8A
void _SET_ESCALATION_LEVEL_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6BF0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ESCALATION_LEVEL_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, int 1..3) -> 144be3140: perception component 0x40 +0x16C = int; syntheticslab sets it beside _SET_PED_PERCEPTION_PROFILE (0x6B61: 3 with 0x10B916AA, 1 with 0x4F492F6E); after SET_ENABLE_SCUBA; level meaning guessed"
}
```
