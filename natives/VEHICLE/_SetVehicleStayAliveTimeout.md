---
ns: VEHICLE
aliases: ["_SET_VEHICLE_STALLED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_STAY_ALIVE_TIMEOUT

```c
// 0x422CD0CBFB0FA862
void _SET_VEHICLE_STAY_ALIVE_TIMEOUT(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A94840",
 "calls": 17,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_STAY_ALIVE_TIMEOUT",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component byte +0x10 |= 0x80 and +0x38 = now | 600000 (a 10-minute timer); called on wrecked/accident vehicles after SET_VEHICLE_UNDRIVEABLE, SET_TRANSPORT_CONFIG_FLAG and tyre bursts."
}
```
