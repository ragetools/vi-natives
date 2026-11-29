---
ns: VOLUME
confidence: rage.tools estimate low
---
## _ATTACH_VOLUME_LOCK_TO_ENTITY

```c
// 0x46D70CF796A253D2
void _ATTACH_VOLUME_LOCK_TO_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A7F0A0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VOLUME::_ATTACH_VOLUME_LOCK_TO_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id, entity): entity (CDynamicEntity check) and id passed to 1417cb4d0 -> 141a30940 on manager DAT_14a4bbff8; shared.story000 passes the id returned by 0x48D47A74CAE28E47 (shipped _GET_VOLUME_LOCK_REQUEST_FAILURE_REASON, doubtful) and a stored entity; after ATTACH_VEHICLE_TO_TRAILER; subsystem guessed"
}
```
