---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _GET_WANTED_INCIDENT_RADIUS

```c
// 0xA738577037841648
float _GET_WANTED_INCIDENT_RADIUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88250",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(incidentId) -> float: 1420a15d0 wanted incidents only (+0x2b58==1), 140f4bc40 picks a float from the incident's tuning record (+0xb224) by flags +0xb26e bit0/bit2 and +0xb26f bit5/bit7 (offsets +0x24..+0x4c); shared.cs pairs it with _GET_WANTED_INCIDENT_SEARCH_RADIUS (incident) and 0xCBFB (type args) and clamps it to the search radius; sorts between _GET_WANTED_INCIDENT_INFO and _SEARCH_RADIUS"
}
```
