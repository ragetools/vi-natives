---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_DISPATCH_ALLOWED_FOR_INCIDENT

```c
// 0x8A31B74018B9ED44
void _SET_DISPATCH_ALLOWED_FOR_INCIDENT(int p0, BOOL p1);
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
 "estimate": "LAW::_SET_DISPATCH_ALLOWED_FOR_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, bool): FUN_143e96890 resolves the incident (FUN_141397390, pool DAT_14a02ceb8 by +0x2c2c) and, if +0x2b58 == 1, sets bit 6 of +0xb272; ids come from _GET_WANTED_INCIDENT_FOR_PED(player, 0, 1) after a vehicle theft check; meaning of the bit unread; between SET_CLOUD_SETTINGS_OVERRIDE and 0xC728, below SET_DISPATCH_COPS_FOR_PLAYER"
}
```
