---
ns: PED
confidence: rage.tools estimate low
---
## _CHECK_PED_COMBAT_STATE

```c
// 0x6428F39CE8F198F5
BOOL _CHECK_PED_COMBAT_STATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC7620",
 "calls": 114,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_CHECK_PED_COMBAT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "state 0..3 -> bit state+7 of the bitset +0x10 of ped component 1450bd950; scripts read states 0 and 1 before TASK_PUT_PED_DIRECTLY_INTO_COVER and beside IS_PED_GOING_INTO_COVER"
}
```
