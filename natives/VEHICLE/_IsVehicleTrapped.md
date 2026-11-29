---
ns: VEHICLE
aliases: ["IS_VEHICLE_WEAPON_DISABLED"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_TRAPPED

```c
// 0x8153E3B13D5ED0D2
BOOL _IS_VEHICLE_TRAPPED(Entity p0);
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
 "estimate_evidence": "confidence:low: (veh)->bool: 1450c9890 = vehicle comp 144db7a10 byte +0x224 bit 2 (same component that A647 writes max speed to); scripts treat it as a failure state: '!IS_VEHICLE_DRIVEABLE || 8153' and '8153 || GET_ENTITY_UPRIGHT_VALUE < -0.4' trigger recovery; bracket (STUCK_TIMER_UP,TYRE_BURST)",
 "scripthook_vi_guess": "IS_VEHICLE_WEAPON_DISABLED",
 "scripthook_vi_confidence": "inferred-medium"
}
```
