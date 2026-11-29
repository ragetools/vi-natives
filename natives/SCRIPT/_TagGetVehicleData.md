---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_VEHICLE_DATA

```c
// 0x6D35B9EE98B2FDA3
BOOL _TAG_GET_VEHICLE_DATA(unsigned int p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04467B20",
 "calls": 149,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_144471f00 -> FUN_1429f61e0(mgr FUN_14546c500, name, set): current script context -> sorted set list (key arg2) -> sorted entries (key arg1) -> copies the 48-byte record to arg3, returns found; call sites pass the same name hash later given to 0xEB4FCC8E8A932C82 (vehicle) and a set hash (0x44CA0335 = racejetskies), then place the vehicle with the record coords+heading; sorts before its getter b"
}
```
