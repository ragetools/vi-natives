---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _START_VEHICLE_CONTROL_INPUT

```c
// 0xD37DE96EBD7E76AF
void _START_VEHICLE_CONTROL_INPUT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03808310",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_START_VEHICLE_CONTROL_INPUT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh, input hash): 143808460 finds the 0x48-byte entry on the input component FUN_144ec2d10 (+0x9c/+0xa0) and sets +0x44=1 and +0x3c = time DAT_14abbef40; script calls it after 0x15A3 (struct of inputs) with the same hash; A6B7 sets +0x45 instead; verb is a guess"
}
```
