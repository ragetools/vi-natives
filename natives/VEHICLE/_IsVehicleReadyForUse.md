---
ns: VEHICLE
aliases: ["IS_VEHICLE_PROP_SET_LOADED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_VEHICLE_READY_FOR_USE

```c
// 0x2A7DC0588CE58015
BOOL _IS_VEHICLE_READY_FOR_USE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A540",
 "calls": 47,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Returns state ladder 144aa71c0 == 6: 1 no vehicle, 4 no component 0x1E, 2/3 while 145430270(comp,0/1) busy, 5 when 144db6340 +0x678 bit 0 set, else 6; 46 call sites wait on it with 0x070E before placing the vehicle. | third blind reading agrees: _IS_VEHICLE_READY"
}
```
