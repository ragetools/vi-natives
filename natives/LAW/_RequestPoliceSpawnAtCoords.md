---
ns: LAW
confidence: rage.tools estimate low
---
## _REQUEST_POLICE_SPAWN_AT_COORDS

```c
// 0x40EE23F48CCDCC65
BOOL _REQUEST_POLICE_SPAWN_AT_COORDS(Vector3 p0, Vector3 p1, int p2, Ped p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E8F7F0",
 "calls": 10,
 "arg_cells": 9,
 "return_cells": 1,
 "estimate": "LAW::_REQUEST_POLICE_SPAWN_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "takes the ped's law incident (shared with REPORT_POLICE_SPOTTED_PLAYER) and asks the law manager 0x14a9515f0 to place a response at the transform; scripts pass _TAG_GET_TRANSFORM output, player ped and retry until true"
}
```
