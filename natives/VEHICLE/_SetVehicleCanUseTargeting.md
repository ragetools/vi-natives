---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CLAIMED_BY_PLAYER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_VEHICLE_CAN_USE_TARGETING

```c
// 0x50A8695BA4DD157D
void _SET_VEHICLE_CAN_USE_TARGETING(Vehicle p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A925D0",
 "calls": 46,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Targeting component (shared with SET_VEHICLE_CAN_BE_TARGETTED, SET_ENTITY_TARGETTABLE, homing lockon) flag +0x10 bit 11 set when false, cleared (component created) when true; scripts pass 0 together with SET_VEHICLE_CAN_BE_TARGETTED(0) | third blind reading agrees: _SET_VEHICLE_CAN_TARGETING_LOCK_ON"
}
```
