---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_MAX_AMMO_IN_CLIP_BY_GUID

```c
// 0x8110F5FB7875F2D7
int _GET_MAX_AMMO_IN_CLIP_BY_GUID(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A84100",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(weapon key, &System.Guid) -> int: 1410ff7b0 reads the guid, weapon table DAT_14a922bd8 (140b44d50) -> +0x198 map finds the instance, 140b7a090 + 140bff460 compute the clip size; shared falls back to GET_MAX_AMMO_IN_CLIP when it returns 0; X_SUFFIX sorts before GET_MAX_AMMO_IN_CLIP"
}
```
