---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEAPONTYPE_OF_PED_WEAPON_GUID

```c
// 0xDCE05283B904C370
int _GET_WEAPONTYPE_OF_PED_WEAPON_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A87CC0",
 "calls": 75,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "CPed, &weapon GUID -> 1410ff6f0, returns a weapon hash; callers feed the GUID from GET_PED_WEAPON_GUID_AT_ATTACH_POINT and compare with weapon hashes; first handler after GET_WEAPONTYPE_GROUP"
}
```
