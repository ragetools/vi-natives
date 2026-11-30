---
ns: VEHICLE
aliases: ["SET_VEHICLE_CHEAT_POWER_INCREASE", "_SET_VEHICLE_CONTROL_RESPONSE_SCALE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_VEHICLE_CHEAT_POWER_INCREASE

```c
// 0xAD41E5E73182066B
void _SET_VEHICLE_CHEAT_POWER_INCREASE(Vehicle p0, float value);
```

## Parameters
* **p0**:
* **value**:

## Research
```json
{
 "rva": "0x04A92630",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) writes the first float of the vehicle control component's settings block (+0x78) and marks it dirty; one call (moneykidnap, 0.5) on a damaged vehicle; official name fits signature and window, behaviour unconfirmed | blind second reading: SET_VEHICLE_CHEAT_POWER_INCREASE",
 "scripthook_vi_guess": "SET_VEHICLE_CHEAT_POWER_INCREASE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
