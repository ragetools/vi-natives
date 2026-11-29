---
ns: LAW
confidence: rage.tools estimate low
---
## _REMOVE_INCIDENT_PARTICIPANT

```c
// 0xAEF2ADBC05DF3388
BOOL _REMOVE_INCIDENT_PARTICIPANT(int p0, int p1);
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
 "estimate": "LAW::_REMOVE_INCIDENT_PARTICIPANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, int) -> bool: incident 141397390 then 142f42870 searches its list (+0x174 count, 0x110-byte entries, key +0x108); sorts between REMOVE_FROM_ITEMSET and _REMOVE_OUTFIT_COLLECTION_ITEM"
}
```
