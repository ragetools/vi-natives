---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_ALERTED

```c
// 0xFF6F18C5F9E9CDA0
void _SET_WANTED_ALERTED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91A50",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_ALERTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id): FUN_143e95560 sets bit 1 of +0xb246 on a type-1 incident (one-shot, no bool); scripts pass _GET_WANTED_INCIDENT_FOR_PED(player, 0, 0); meaning unread; after 0xC2F0"
}
```
