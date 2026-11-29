---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CAN_VEHICLE_PARTS_BREAK

```c
// 0xAB22C6F2876507BD
BOOL _CAN_VEHICLE_PARTS_BREAK(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78A80",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_CAN_VEHICLE_PARTS_BREAK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle -> !(damage component +0x2b0 bit 0); getter of 0x5F3B5E8B3A87F93A (bit 0 = !toggle); scripts: if false -> 5F3B(veh,1); sorts after 7E41 and before CF82/_DISABLE_VEHICLE_PART_BREAKING; meaning of bit 0 is a guess"
}
```
