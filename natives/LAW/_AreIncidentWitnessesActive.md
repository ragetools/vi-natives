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
 "estimate_evidence": "confidence:low: (incident id, bool) -> bool: FUN_143eb8f10 finds the incident (FUN_141397390), requires +0x2b58 == 1 and (bool or not vfunc +0x88), then FUN_1451ad1b0; just before shipped ARE_WITNESSES_ACTIVE, whose ped form it mirrors"
}
```
