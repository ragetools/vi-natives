---
ns: MISC
aliases: ["_REMOVE_INCIDENT_PARTICIPANT"]
confidence: rage.tools estimate low
---
## _REMOVE_INCIDENT_ENTRY

```c
// 0xAEF2ADBC05DF3388
BOOL _REMOVE_INCIDENT_ENTRY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8F050",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_REMOVE_INCIDENT_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the incident (141397390), finds the 0x110-byte entry of its list (+0x174 count, key +0x108) equal to id, compacts the list and frees the entry; true if removed; script guards with IS_INCIDENT_VALID"
}
```
