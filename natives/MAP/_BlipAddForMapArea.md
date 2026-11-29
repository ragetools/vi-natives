---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _BLIP_ADD_FOR_MAP_AREA

```c
// 0xBC36B10812F5D5B8
int _BLIP_ADD_FOR_MAP_AREA(unsigned int p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x044BC150",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(blip style hash, script area id, bool, bool) -> blip; 145bb8b20; 9 calls, areas from _TAG_GET_AREA / _GET_SCRIPT_AREA_FROM_NAME_HASH (gated on _GET_SCRIPT_AREA_NAME_HASH and IS_LAW_INCIDENT_ACTIVE), styles 0x6D6BE4B8/0x1857A152; sorts before BLIP_ADD_FOR_RADIUS"
}
```
