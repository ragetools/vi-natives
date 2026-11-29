---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _RESET_ROUTE_IN_GPS_SLOT

```c
// 0x1C9988A5E9EC7241
void _RESET_ROUTE_IN_GPS_SLOT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C12000",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(slot) -> 143c28a50: GPS manager 140936f40 +0x30 -> 142a78ff0 -> 142a79010(slot route +0x2fa10, 0): sets the clear flag +0x2c once, zeroes the request qword +0x2fa10 that 0x985F tests and calls 142a78a20(route, 1, 0); one call (0); family of _HAS_ROUTE_IN_GPS_SLOT/_STOP_ROUTE_IN_GPS_SLOT"
}
```
