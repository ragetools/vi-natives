---
ns: VEHICLE
aliases: ["GET_VEHICLE_IS_DUMMY"]
confidence: rage.tools estimate low
---
## _VEHICLE_ITEM_EXISTS

```c
// 0x34EC359184E16AE4
BOOL _VEHICLE_ITEM_EXISTS(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A96E20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_VEHICLE_ITEM_EXISTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (i64 item key) -> bool: 144a98b80 -> 1404a22b0 searches the item table DAT_14a922f30 (entries in DAT_14ab83ec0, key +0x20) and touches the entry (1400bf810); shared passes a vehicle item key before the IS_VEHICLE_ natives 0xD6AE / 0x6849; sorts after _VEHICLE_IS_ and before VEHICLE_WAYPOINT_",
 "scripthook_vi_guess": "GET_VEHICLE_IS_DUMMY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
