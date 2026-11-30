---
ns: LAW
confidence: rage.tools estimate low
---
## _ARE_INCIDENT_WITNESSES_ACTIVE

```c
// 0x6FD10A05F266475D
BOOL _ARE_INCIDENT_WITNESSES_ACTIVE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E82B70",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_ARE_INCIDENT_WITNESSES_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "finds incident by id (0x141397390), requires state +0x2b58==1, optional vfunc +0x88 check, then distance/visibility test shared with _HAS_LAW_LOST_TRACK_OF_PED; scripts pass _GET_WANTED_INCIDENT_FOR_PED and clear wanted level when false"
}
```
