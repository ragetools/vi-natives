---
ns: VEHICLE
aliases: ["_IS_VEHICLE_USABLE_BY_SCRIPT"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_TREATED_AS_MISSION

```c
// 0x12AA8DACC19C47DC
BOOL _IS_VEHICLE_TREATED_AS_MISSION(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C0D80",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_TREATED_AS_MISSION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f3a90: CVehicle; true when a global override is set or model flags (+0x414 bit30/+0x408 bit7) hold, else pop-type byte +0xfa is 7/8 (mission/replay); story requires it of both the player's and partner's vehicles"
}
```
