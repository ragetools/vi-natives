---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_INTERIOR_MUD_LEVEL

```c
// 0x5575CDEB38C8B5A0
void _SET_INTERIOR_MUD_LEVEL(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A90070",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_INTERIOR_MUD_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float 0..1) -> dirt component 144ec8c40, 140967b90 layer 2 (SET_VEHICLE_DIRT_LEVEL writes layer 0); 0x64F3 zeroes this layer; shared.cs sets it to 0 with dirt and 0x9B34; layer meaning is the model's estimate"
}
```
