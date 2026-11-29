---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _GET_WEAPON_OBJECT_GUID

```c
// 0x9F82522B74A82A30
void _GET_WEAPON_OBJECT_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E886A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(object, &guid) void: 143eaf2d0 writes the null Guid (DAT_14abb6900/908), resolves the object (14133bbd0), component 144eaa5c0(+0x9c) and copies its 16-byte Guid at +0x2010/+0x2018; carjackingfightback compares it with null then SET_CURRENT_PED_WEAPON_BY_GUID; unordered bracket, sorts after GET_WANTED_SCORE"
}
```
