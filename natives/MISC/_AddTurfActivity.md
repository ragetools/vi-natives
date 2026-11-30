---
ns: MISC
aliases: ["_ADD_TERRITORY_ACTIVITY"]
confidence: rage.tools estimate low
---
## _ADD_TURF_ACTIVITY

```c
// 0x581750061E0C2116
void _ADD_TURF_ACTIVITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C050F0",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_ADD_TURF_ACTIVITY",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound hash, activity hash): checks the activity is in the compound definition list (+0xb0, stride 0x24) and inserts it into the compound's active map (+0x80/+0x88). Drug-kingpin compound script adds two hashes after printing an objective."
}
```
