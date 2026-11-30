---
ns: VEHICLE
aliases: ["GET_VEHICLE_WINDOW_TINT"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_WINDOW_TINT

```c
// 0x7B4F18B61EF608EC
int _GET_VEHICLE_WINDOW_TINT(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87500",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_WINDOW_TINT",
 "estimate_confidence": "low",
 "estimate_evidence": "Official name in window, int(Vehicle): returns 1 when the vehicle inventory holds a fitted item of type 0x86 (filter 0xF67067EF), else -1 (GTA V's none value); a script clears a transport flag when it is below 1."
}
```
