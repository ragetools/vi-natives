---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_ALLOW_SCRIPTED_INPUT

```c
// 0x94B68849B4AE98AD
void _SET_VEHICLE_ALLOW_SCRIPTED_INPUT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91D20",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_ALLOW_SCRIPTED_INPUT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9f2a0: component 144fe37f0 hash map lookup of the hash at DAT_146dc9d60+0x68, needs control component 144ec2d10 and entry byte +0x18 == 1, then 143d1f340(entry, bool); one caller sets it on the articulated-arm vehicle before 0x44910DF88ADCA835; after SET_VEHICLE_ALLOW_NO_PASSENGERS_LOCKON"
}
```
