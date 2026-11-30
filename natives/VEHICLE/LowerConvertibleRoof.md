---
ns: VEHICLE
aliases: ["_LOCK_VEHICLE_INTERACTION"]
confidence: rage.tools exe-ghidra-official
---
## LOWER_CONVERTIBLE_ROOF

```c
// 0x2B04D92D74EB602D
void LOWER_CONVERTIBLE_ROOF(Vehicle p0, BOOL instantlyLower);
```

## Parameters
* **p0**:
* **instantlyLower**:

## Research
```json
{
 "rva": "0x04A8BAF0",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Vehicle comp 0xC sets property 0xA20456F1=bool and 0x2071354C=0x33 (sibling 0x7B97 writes 0x32); scripts call it after IS_VEHICLE_A_CONVERTIBLE then ROLL_DOWN_WINDOWS; official GTA V name, (Vehicle,BOOL) fits, sorts before LOWER_FORKLIFT_FORKS.",
 "estimate": "VEHICLE::_LOCK_VEHICLE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,bool): 145ad67f0 -> 14121dde0 on vehicle comp 0xC (144ec2d10): sets property 0xA20456F1=bool and 0x2071354C=0x33 via 145299a50, re-syncs comp 0x1E +0x4e9; sibling 0x7B979FB614C5499E sets the same property with 0x32; set to 1 with SET_VEHICLE_DOORS_LOCKED / SET_VEHICLE_NOT_STEALABLE_AMBIENTLY, reset to 0 on release; meaning of the property not resolved"
}
```
