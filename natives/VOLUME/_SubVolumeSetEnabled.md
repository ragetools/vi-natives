---
ns: VOLUME
confidence: rage.tools estimate low
---
## _SUB_VOLUME_SET_ENABLED

```c
// 0x37B74C570D5DE885
void _SUB_VOLUME_SET_ENABLED(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044651F0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VOLUME::_SUB_VOLUME_SET_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(volume, bool, bool) -> 14447b570: finds the volume id in table 0x14a9e88c0 (0x20-byte entries), removes or adds an entry that blocks navmesh/scenarios in the volume (shares blocking-volume code); scripts pass _TAG_GET_VOLUME"
}
```
