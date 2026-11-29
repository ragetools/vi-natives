---
ns: LAW
confidence: rage.tools estimate low
---
## _HALT_INCIDENT

```c
// 0x075570F6E288FDC5
void _HALT_INCIDENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E825E0",
 "calls": 79,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_HALT_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id): FUN_141397390 finds the incident in pool DAT_14a02ceb8 by id +0x2c2c; when +0x2b58 == 1 calls FUN_145bb9d70(incident, 0) which sets +0xb26e bit 2, +0xaca8 |= 0xf and runs 145bba060; scripts call it with the incident id when the player is involved, beside dispatch/report disablers; verb chosen to sort before 0x9E16"
}
```
