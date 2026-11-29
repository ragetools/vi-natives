---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ASSIGNED_LOCATION_SLOT_ID

```c
// 0x8292BC7DDD7DFB5C
int _GET_ASSIGNED_LOCATION_SLOT_ID(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD0AB0",
 "calls": 117,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ASSIGNED_LOCATION_SLOT_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: renamed for order: handler 0x3cd0ab0 lies between _FORCE_GAMEPLAY_CAM_HEADING_LIMITS (0x3cd0940) and GET_CAM_COORD (0x3cd0b80), so the first-pass GET_LOCATION_* cannot hold; 0x142f6a610(hash,index) on the 0x149e25070 table walks the 0x40-stride slots (+0x4c/+0x50) and 0x145ed08b0 returns, for the slot entity, +0x140 of its component 0x4BA17616 (\"discovery\") else slot +0x2c; scripts"
}
```
