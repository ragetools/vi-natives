---
ns: LAW
confidence: rage.tools estimate low
---
## _REQUEST_POLICE_SPAWN_AT_COORDS

```c
// 0x40EE23F48CCDCC65
BOOL _REQUEST_POLICE_SPAWN_AT_COORDS(Vector3 p0, Vector3 p1, int p2, Entity p3, int p4, BOOL p5);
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
 "estimate_evidence": "confidence:low: (coords, direction, type hash, ped, jurisdiction, bool) -> bool: FUN_143e97550 takes the ped law component (FUN_1420a0320, default jurisdiction +0xcc00) and its incident (FUN_140e4f370), then FUN_142f38e10 rejects a blocked position (FUN_142f39060 on incident +0x2ab8), normalises the direction, looks the hash up in table 0x149e40a68+0x158 and appends a 0x40-byte (entry, pos, dir, 1"
}
```
