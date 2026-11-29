---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_INCIDENT_DISPATCH_ENABLED

```c
// 0x37C62CA51CFFFBFF
void _SET_INCIDENT_DISPATCH_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90830",
 "calls": 83,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_INCIDENT_DISPATCH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool): FUN_143e962c0 resolves the incident (FUN_141397390) and stores !bool in bit 1 of byte +0x2c20; scripts pass the wanted incident beside REPORT_POLICE_SPOTTED_PLAYER and _SET_CUSTOM_LAW_DISPATCH_RESPONSE; what the bit stops is unread; after 0xBCDD, before 0x17F3"
}
```
