---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CAN_VEHICLE_PARTS_BE_DAMAGED

```c
// 0x7E4128590A47CC92
BOOL _CAN_VEHICLE_PARTS_BE_DAMAGED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78A20",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_CAN_VEHICLE_PARTS_BE_DAMAGED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> !(damage component FUN_144db7b80 +0x2b0 bit 2); getter of 0x763A381E2860FF6B (sets bit 2 = !toggle); scripts: if true -> SET_ENTITY_PROOFS, SET_DISABLE_VEHICLE_PETROL_TANK_FIRES, 763A(veh,0); block 0x2b78 sorted, must be < _DISABLE_VEHICLE_PART_BREAKING; meaning of the bit is a guess"
}
```
