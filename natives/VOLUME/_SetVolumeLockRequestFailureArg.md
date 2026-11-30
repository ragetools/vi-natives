---
ns: VOLUME
aliases: ["_SET_VOLUME_LOCK_PRIORITY"]
confidence: rage.tools estimate low
---
## _SET_VOLUME_LOCK_REQUEST_FAILURE_ARG

```c
// 0xD9EA41BA8BC5573A
void _SET_VOLUME_LOCK_REQUEST_FAILURE_ARG(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A95130",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VOLUME::_SET_VOLUME_LOCK_REQUEST_FAILURE_ARG",
 "estimate_confidence": "low",
 "estimate_evidence": "Volume lock manager: record of the request id (same lookup as GET_VOLUME_LOCK_REQUEST_STATUS/_RELEASE_LOCK_VOLUME), if its flag bit 0 is set writes int +0xe4; gamemodes calls it right after REQUEST_VOLUME_LOCK_WITH_ARGS succeeds."
}
```
