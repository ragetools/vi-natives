---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _GET_ROUTE_LENGTH_IN_GPS_SLOT

```c
// 0x8831E3130CC3E2F3
float _GET_ROUTE_LENGTH_IN_GPS_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C4B0",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(slot) -> 143c2dd80: GPS manager slot float +0x2fa78, the field GET_GPS_BLIP_ROUTE_LENGTH reads for slot 1 (144484a30); vocabulary of _STOP_ROUTE_IN_GPS_SLOT"
}
```
