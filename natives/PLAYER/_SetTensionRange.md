---
ns: PLAYER
aliases: ["_SET_THREAT_RESPONSE_RANGE"]
confidence: rage.tools estimate low
---
## _SET_TENSION_RANGE

```c
// 0x30E8571B2AD85E6A
void _SET_TENSION_RANGE(Ped p0, float p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04508E00",
 "calls": 57,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_TENSION_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "same ped component +0x174/+0x178 = the two floats; scripts pass (ped,0,30), (ped,0,1000), (ped,-1,0) beside relationship group, combat attribute and config-flag setup"
}
```
