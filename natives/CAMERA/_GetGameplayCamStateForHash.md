---
ns: CAMERA
confidence: rage.tools estimate low
---
## _GET_GAMEPLAY_CAM_STATE_FOR_HASH

```c
// 0xB701846E24BBE5E4
unsigned int _GET_GAMEPLAY_CAM_STATE_FOR_HASH(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2020",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "CAMERA::_GET_GAMEPLAY_CAM_STATE_FOR_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int) -> uint: gameplay camera director FUN_145073c10 +0x238, then 144215b10(+0x1ec, +0x1f0, hash, int); scripts pass 0xCF3F603E and accept 0 or 4; bracket GET_GAMEPLAY_CAM_ROT.._GET_HASH_OF_LOCATION_TYPE"
}
```
