---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_DISPATCH_ARRIVAL_DELAY_FOR_INCIDENT

```c
// 0x4095C5D4D9C37B64
void _SET_DISPATCH_ARRIVAL_DELAY_FOR_INCIDENT(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E90330",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_DISPATCH_ARRIVAL_DELAY_FOR_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (incident id, float) -> void: 143e96800 stores the float at +0x3fb0 of the incident sub-object +0x2aa0; introprologue passes 30.0 and later 15.0 after a 30 s timer, beside _SET_WANTED_ACTIVE_FLAG; the delay reading rests on those values"
}
```
