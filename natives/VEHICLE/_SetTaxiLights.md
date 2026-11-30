---
ns: VEHICLE
aliases: ["_SET_TRAFFIC_LIGHT_STATE_FOR_VEHICLE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_TAXI_LIGHTS

```c
// 0x79C3A6DD968D5E7B
void _SET_TAXI_LIGHTS(Vehicle p0, BOOL state);
```

## Parameters
* **p0**:
* **state**:

## Research
```json
{
 "rva": "0x04A91550",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, bool): vehicle types <= 6 only, lights/siren state component (shared with SET_VEHICLE_FULLBEAM/INDICATOR_LIGHTS) set via descriptor 1466cea00 mode 4; callers turn engine and lights on, then this, then SET_VEHICLE_BRAKE_LIGHTS; planesmuggling planes | blind second reading: SET_TAXI_LIGHTS"
}
```
