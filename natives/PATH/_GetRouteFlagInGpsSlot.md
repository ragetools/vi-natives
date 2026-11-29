---
ns: PATH
confidence: rage.tools estimate low
---
## _GET_ROUTE_FLAG_IN_GPS_SLOT

```c
// 0xA6B3CD9B125884DC
BOOL _GET_ROUTE_FLAG_IN_GPS_SLOT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C210",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PATH::_GET_ROUTE_FLAG_IN_GPS_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (slot) -> 143c2de40: GPS manager 140936f40 slot -> byte +0x2fa48; the setter is 0x6EE1E720B7892B16 (143c24050 -> 142a77f40). Scripts read slot 1 then set it"
}
```
