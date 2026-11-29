---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## GET_VEHICLE_PLATE_TYPE

```c
// 0x326D86CE4371B078
unsigned int GET_VEHICLE_PLATE_TYPE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A87090",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "GTA V name, untaken, Vehicle -> int, sorts PETROL_TANK_HEALTH < PLATE_TYPE < TRAILER_VEHICLE; 144aaa7a0 returns 3 with no vehicle, 2 or 0 from fitted items against the list +0x46c/+0x470; the caller switches on 0/1 and reads bones joaat(\"plate_f\") 0x03E3E512 and joaat(\"plate_r\") 0x567B0A43",
 "scripthook_vi_guess": "GET_VEHICLE_PLATE_TYPE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
