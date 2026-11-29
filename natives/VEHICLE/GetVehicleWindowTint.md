---
ns: VEHICLE
confidence: rage.tools estimate low
---
## GET_VEHICLE_WINDOW_TINT

```c
// 0x7B4F18B61EF608EC
int GET_VEHICLE_WINDOW_TINT(Entity p0);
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
 "estimate": "VEHICLE::GET_VEHICLE_WINDOW_TINT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: GTA V name, untaken, Vehicle -> int, sorts WHEELS_* < WINDOW_TINT < VOLUME_*; 144aaa4c0 returns 1 when component 144e681d0 holds a fitted item of type 0x86 (filter 0xF67067EF), else -1, like V's tint index; that type 0x86 is the tint is unverified"
}
```
