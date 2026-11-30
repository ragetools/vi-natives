---
ns: LAW
aliases: ["_SET_DISPATCH_BLOCKED_FOR_INCIDENT"]
confidence: rage.tools estimate low
---
## _SET_CRIME_INCIDENT_DISPATCH_FLAGS

```c
// 0xC728BBA9810D5D01
void _SET_CRIME_INCIDENT_DISPATCH_FLAGS(int p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03E90380",
 "calls": 39,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_SET_CRIME_INCIDENT_DISPATCH_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "143e96790 resolves the incident; unless force, returns when vfunc +0x88 is true; then ORs or clears the mask in byte +0x114 of sub-object +0x2ab8; scripts pass (incident, 8, 1, 0) when wanted level is 0"
}
```
