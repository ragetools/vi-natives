---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_DEFENSIVE_SCRIPT_AREA

```c
// 0x1B308158B82E9C5D
unsigned int _GET_PED_DEFENSIVE_SCRIPT_AREA(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2C20",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, bool) -> int: same component and primary/secondary pick as _GET_PED_DEFENSIVE_VOLUME (+0x1b90, or *(+0x1b78) when bool), but reads +0x10 -> +0x14, the script-area id; scripts compare it with 0x2C024B662D58A645 (script area by name) and pass it to 0x375442F8 (delete script area); sorts before _GET_PED_DEFENSIVE_VOLUME"
}
```
