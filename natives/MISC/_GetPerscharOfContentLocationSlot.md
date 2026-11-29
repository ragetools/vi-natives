---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_PERSCHAR_OF_CONTENT_LOCATION_SLOT

```c
// 0x7C18D4585F0BA630
int _GET_PERSCHAR_OF_CONTENT_LOCATION_SLOT(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2D20",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "({location, index} in one cell) -> hash: 142f6a270 returns slot[index]+0x10 of the sub-object 0x04B1 counts; scripts loop over the slots and feed the hash to _QUERY_PERSCHAR_INDEX_FROM_HASH -> _GET_PERSCHAR_PED_INDEX then SET_ENTITY_AS_MISSION_ENTITY; PERSCHAR sorts between GET_PED_DEFENSIVE_VOLUME and GET_POSIX_TIME"
}
```
