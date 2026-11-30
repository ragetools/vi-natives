---
ns: LAW
aliases: ["_SET_DISPATCH_ALLOWED_FOR_INCIDENT"]
confidence: rage.tools estimate low
---
## _SET_CRIME_INCIDENT_DISPATCH_ALLOWED

```c
// 0x8A31B74018B9ED44
void _SET_CRIME_INCIDENT_DISPATCH_ALLOWED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90290",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_CRIME_INCIDENT_DISPATCH_ALLOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the incident; if active sets bit 6 of +0xb272 to toggle; scripts pass _GET_WANTED_INCIDENT_FOR_PED ids, set when the player is unwanted (with config flag 1034) and cleared when wanted"
}
```
