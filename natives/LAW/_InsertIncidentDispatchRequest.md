---
ns: LAW
confidence: rage.tools estimate low
---
## _INSERT_INCIDENT_DISPATCH_REQUEST

```c
// 0x8575899695989DB0
unsigned int _INSERT_INCIDENT_DISPATCH_REQUEST(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E827B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "LAW::_INSERT_INCIDENT_DISPATCH_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, struct*) -> int: 0x143eb95a0 finds the incident (0x141397390, pool 0x14a02ceb8) and passes the struct to 0x142f42760; scripts fill the struct (f_14 2.0, f_18 99, f_20 0x92C1E0F0) first; struct meaning not traced; must sort after 0x55DF and 0x7022"
}
```
