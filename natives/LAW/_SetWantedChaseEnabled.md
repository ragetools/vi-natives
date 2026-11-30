---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_CHASE_ENABLED

```c
// 0x21BDB85D84375015
void _SET_WANTED_CHASE_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91B00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_CHASE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes the bool to byte +0x2c24 of the wanted incident (beside the +0x2c20 bits); robbergetawaydriver sets 1 right after REPORT_POLICE_SPOTTED_PLAYER on the getaway ped."
}
```
