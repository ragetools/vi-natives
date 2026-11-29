---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _GET_POINTS_COUNT_OF_ROUTE_IN_GPS_SLOT

```c
// 0x5A9D873E78161EBA
int _GET_POINTS_COUNT_OF_ROUTE_IN_GPS_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C0F0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(gps slot) -> int: the first int of the GPS slot record, the count 0xD60E bounds its index by; the caller clamps it to 450; sorts after 0xD60E"
}
```
