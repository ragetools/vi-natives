---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_WANTED_LAW_INCIDENT_OWNER_THREAD

```c
// 0xB26AD661DC03CFB8
int _GET_WANTED_LAW_INCIDENT_OWNER_THREAD(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E88410",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(incidentId, includeInactive) -> int: 143eaf420 returns +0xb1c0 of a wanted incident (default -2); scripts compare it with a stored GET_ID_OF_THIS_THREAD and call setter 0xF1DA91BC5BD3E664(incident, threadId, 0), or test >0; name bent to sort after _GET_WANTED_INCIDENT_TYPE_SEARCH_RADIUS"
}
```
