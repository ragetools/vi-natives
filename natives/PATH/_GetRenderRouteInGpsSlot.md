---
ns: PATH
aliases: ["_GET_ROUTE_FLAG_IN_GPS_SLOT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_RENDER_ROUTE_IN_GPS_SLOT

```c
// 0xA6B3CD9B125884DC
BOOL _GET_RENDER_ROUTE_IN_GPS_SLOT(int slot);
```

## Parameters
* **slot**:

## Return value

## Research
```json
{
 "rva": "0x03C0C210",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "GPS manager slot -> byte +0x2fa48; setter is 0x6EE1E720B7892B16. Scripts read slot 1 and clear it while towing a vehicle, set it again afterwards. Flag meaning guessed (route drawn). | third blind reading agrees: _GET_RENDER_ROUTE_IN_GPS_SLOT"
}
```
