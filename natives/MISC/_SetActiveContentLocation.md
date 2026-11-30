---
ns: MISC
aliases: ["_SET_ALTERNATE_LOCATION_FLAG"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ACTIVE_CONTENT_LOCATION

```c
// 0x3348F633E2487727
void _SET_ACTIVE_CONTENT_LOCATION(Hash location, BOOL toggle);
```

## Parameters
* **location**:
* **toggle**:

## Research
```json
{
 "rva": "0x03CD63A0",
 "calls": 158,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Registers/unregisters the location for the current script, then sets flags 4/5 on the 0x149e25070 content-location record and refreshes it; scripts clear it (0) beside _STOP_ROUTE_IN_GPS_SLOT. | third blind reading agrees: _SET_ACTIVE_CONTENT_LOCATION"
}
```
