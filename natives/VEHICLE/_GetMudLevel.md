---
ns: VEHICLE
confidence: rage.tools exe-ghidra-consensus
---
## _GET_MUD_LEVEL

```c
// 0x0A701377E82B5CF3
float _GET_MUD_LEVEL(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A849E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> dirt component (144ec8c40, shared with GET_VEHICLE_DIRT_LEVEL +0xA4, _GET_INTERIOR_DIRT_LEVEL +0xAC) float +0xBC, 0 when no vehicle; script reads it right after GET_VEHICLE_DIRT_LEVEL; layer guessed | blind second reading: _GET_VEHICLE_MUD_LEVEL"
}
```
