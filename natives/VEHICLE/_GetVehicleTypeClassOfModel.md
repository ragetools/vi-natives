---
ns: VEHICLE
aliases: ["HAS_ASSET_LOADED"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_TYPE_CLASS_OF_MODEL

```c
// 0x0D47F8294BEF4CB2
BOOL _GET_VEHICLE_TYPE_CLASS_OF_MODEL(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F6E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_TYPE_CLASS_OF_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(model)->class: for vehicle model info (type 5) returns 1 for vehicle types 0/2/7/8, 4 for 9/10/11, else 0 (142b22b90 compares +0x1dc); native.cs wraps it beside E3E9/16B2/CB82; noun guessed"
}
```
