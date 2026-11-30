---
ns: VEHICLE
aliases: ["_GET_VEHICLE_INPUT_STATE"]
confidence: rage.tools estimate low
---
## _TRY_GET_VEHICLE_CONTROL_SCHEME

```c
// 0x6FB8352B1760566E
void _TRY_GET_VEHICLE_CONTROL_SCHEME(Vehicle p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03826A80",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRY_GET_VEHICLE_CONTROL_SCHEME",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle -> 14548bea0 -> entity 144da6540 -> +0x10a0 +0x2b40 manager (shared only with 0x1D92/0x128F) fills the out reference through 143819880 with the script handler. Scripts read it and bail when the result is 0."
}
```
