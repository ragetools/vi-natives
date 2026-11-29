---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _TRIGGER_VEHICLE_CONTROL_INPUT

```c
// 0xA6B7FAA17851B238
void _TRIGGER_VEHICLE_CONTROL_INPUT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03808370",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_VEHICLE_CONTROL_INPUT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, hash): input component FUN_144ec2d10, entries 0x48 (+0x9c count, +0xa0 array) by hash; if entry+0x38 == 1 sets +0x45 = 1 (one-shot); hashes 0x227B1BB1/0x79480324/0x51EED1E4 unresolved"
}
```
