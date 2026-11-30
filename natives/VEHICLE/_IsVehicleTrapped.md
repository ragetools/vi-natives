---
ns: VEHICLE
aliases: ["IS_VEHICLE_WEAPON_DISABLED"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_TRAPPED

```c
// 0x8153E3B13D5ED0D2
BOOL _IS_VEHICLE_TRAPPED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8AA90",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_TRAPPED",
 "estimate_confidence": "low",
 "estimate_evidence": "Component 144db7a10 byte +0x224 bit 2, ungated (0xE8C4 is the gated twin); scripts skip or fail when it is set beside IS_VEHICLE_DRIVEABLE. modpapi's IS_VEHICLE_WEAPON_DISABLED sorts outside the window.",
 "scripthook_vi_guess": "IS_VEHICLE_WEAPON_DISABLED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
