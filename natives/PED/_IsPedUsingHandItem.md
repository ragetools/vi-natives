---
ns: PED
aliases: ["_IS_PED_VEHICLE_ENTRY_BLOCKED"]
confidence: rage.tools estimate low
---
## _IS_PED_USING_HAND_ITEM

```c
// 0x2F6EB4591092CCC0
BOOL _IS_PED_USING_HAND_ITEM(Ped p0);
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
 "estimate": "PED::_IS_PED_USING_HAND_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "144c06550: ped's two hand slots (0/1) checked for type 4, then weapon/task/move-network (+0x1EB0 state 0x407CE5EF) and a flag query 1404ecdb0; scripts skip vehicle logic for the player when true; noun a guess"
}
```
