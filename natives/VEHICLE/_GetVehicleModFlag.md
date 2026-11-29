---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MOD_FLAG

```c
// 0x49332DB0E89E355E
BOOL _GET_VEHICLE_MOD_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A86BE0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MOD_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash) -> bool: inventory component 0x1E (144e68150), 143d45710 maps the hash to an index < 0x420 in table DAT_1493f35b8 and tests that bit of +0x3d0; scripts test 0xE6C55472 and item ids; must sort before _GET_VEHICLE_MOD_ITEM_SLOT"
}
```
