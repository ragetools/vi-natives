---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _BLIP_ADD_FOR_MAP_AREA_AT_COORDS

```c
// 0xD25677C4A0CFEB4F
int _BLIP_ADD_FOR_MAP_AREA_AT_COORDS(int p0, int p1, Vector3 p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x044BC0D0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(blip style hash, script area id, coords, bool, bool) -> blip; 1444f8d40; shared func_26EF2F calls 0xBC36B10812F5D5B8 when the coords are zero and this one otherwise, area from _TAG_GET_AREA; X_AT_COORDS sorts before X, both between BLIP_ADD_FOR_ENTITY and BLIP_ADD_FOR_RADIUS (SCRIPT_AREA would not sort, so MAP_AREA)"
}
```
