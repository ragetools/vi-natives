---
ns: VEHICLE
aliases: ["_GET_VEHICLE_SURFACE_DAMAGE_RATIO"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PART_RECEIVED_DAMAGE

```c
// 0xB682036E53B403BE
float _GET_VEHICLE_PART_RECEIVED_DAMAGE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78F90",
 "calls": 29,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PART_RECEIVED_DAMAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "float at damage component +0x68 (siblings 0xC2A9, 0xC26C); scripts threshold it 0.1..0.35 beside bodyshell group damage; noun is a guess"
}
```
