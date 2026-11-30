---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _TRY_GET_VEHICLE_CONTROL_INPUT_VALUE

```c
// 0x2FB102F52A8CC950
BOOL _TRY_GET_VEHICLE_CONTROL_INPUT_VALUE(Vehicle p0, Any p1, Vector3* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03826A10",
 "calls": 8,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(veh, {hash,index}, &float) -> bool: 143826d90, same read as 42BC but type 0 (float, 144df8950) and float out (144ec2d90); scripts test > 0.7/0.75 (brake 0x0E83633C etc.); follows 42BC in address, so the float form cannot end in FLOAT"
}
```
