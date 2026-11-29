---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _START_SCRIPTED_GPS_ROUTE

```c
// 0x4099BB3CF947ADCE
void _START_SCRIPTED_GPS_ROUTE(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C17180",
 "calls": 32,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(script object ref): FUN_143c22860 reads a route descriptor object (colour hash 0x0490DEB3 = \"color_objective\", flags, a points array built from WAYPOINT_RECORDING_GET_COORD) and hands it to the GPS manager 140936f40 with the current thread (144f61e80); bracket START_SCRIPT_FIRE..STOP_* forces START_SCRIPT*, so SCRIPTED is the guessed word"
}
```
