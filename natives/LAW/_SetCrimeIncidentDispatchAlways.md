---
ns: LAW
aliases: ["_SET_DISPATCH_ALWAYS_FOR_INCIDENT"]
confidence: rage.tools estimate low
---
## _SET_CRIME_INCIDENT_DISPATCH_ALWAYS

```c
// 0xC62EB7180D2D9B96
void _SET_CRIME_INCIDENT_DISPATCH_ALWAYS(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E902E0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_CRIME_INCIDENT_DISPATCH_ALWAYS",
 "estimate_confidence": "low",
 "estimate_evidence": "143e96840 resolves the incident by id (141397390) and, on a type-1 incident (+0x2b58), sets bit 60 of flags +0xb240; heist scripts call it with 1 right after 0x37C6(incident,0) beside REPORT_POLICE_SPOTTED_PLAYER; exact meaning unread"
}
```
