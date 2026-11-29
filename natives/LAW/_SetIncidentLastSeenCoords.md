---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _SET_INCIDENT_LAST_SEEN_COORDS

```c
// 0xF851225DB2846A9D
void _SET_INCIDENT_LAST_SEEN_COORDS(int p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90880",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(incident id, coords) -> void: 143e96290 resolves the incident and 142f41010 stores the vector at +0x2b10 when it changed, passes it to the incident's sub-objects (vfuncs +0x160 / +0x140, flag +0x1440) and clears +0x2a00 and the +0x29c0 list; smugglerdeliverymission calls it every 2 s with _GET_WANTED_INCIDENT_FOR_PED(player) and the player's coords; after 0x37C6"
}
```
