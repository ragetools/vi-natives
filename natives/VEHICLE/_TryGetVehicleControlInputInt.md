---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _TRY_GET_VEHICLE_CONTROL_INPUT_INT

```c
// 0x42BCC36F0815FE67
BOOL _TRY_GET_VEHICLE_CONTROL_INPUT_INT(Vehicle p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x038269A0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(veh, {hash,index}, &int) -> bool: 143826e60 reads the input value (143826e10 -> 144ec2da0 on component FUN_144ec2d10), true when its type is 1 (int, the type _SET_VEHICLE_CONTROL_INPUT_INT writes via 144ec3e30), out via 1450487d0; script passes the out to _SET_VEHICLE_CONTROL_INPUT_INT; must sort after _SET_VEHICLE_CONTROL_INPUT_INT and before 2FB1, so the verb is chosen for order"
}
```
