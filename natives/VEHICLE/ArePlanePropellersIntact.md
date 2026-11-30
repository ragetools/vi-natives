---
ns: VEHICLE
aliases: ["_ARE_ALL_PLANE_ENGINES_BROKEN"]
confidence: rage.tools exe-ghidra-medium-official
---
## ARE_PLANE_PROPELLERS_INTACT

```c
// 0xDB6F2B9CDDEE9300
BOOL ARE_PLANE_PROPELLERS_INTACT(Vehicle plane);
```

## Parameters
* **plane**:

## Return value

## Research
```json
{
 "rva": "0x04A97C70",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "vehicle type +0xFA == 1 (plane); true when no entry of the 0x540-byte part array (+0x2c4 count) is broken per the IS_HELI_PART_BROKEN rotor test; scripts require it beside ARE_PLANE_CONTROL_PANELS_INTACT and IS_VEHICLE_DRIVEABLE",
 "estimate": "VEHICLE::_ARE_ALL_PLANE_ENGINES_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 144a97da0: vehicle type byte +0xFA == 1, component 144ebbf10, true when count +0x2c4 is 0 or no 0x540-byte entry passes 145056820; crop-dusting and smuggler plane missions test it beside IS_VEHICLE_DRIVEABLE and body health; entries as engines guessed"
}
```
