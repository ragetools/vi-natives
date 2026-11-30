---
ns: VEHICLE
aliases: ["_SET_OVERRIDE_VEHICLE_THRESHOLD"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_OVERRIDE_VEHICLE_PETROL_TANK_HEALTH

```c
// 0x3D3EFDBC5EF45AE0
void _SET_OVERRIDE_VEHICLE_PETROL_TANK_HEALTH(Vehicle p0, float health);
```

## Parameters
* **p0**:
* **health**:

## Research
```json
{
 "rva": "0x04A8C410",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Writes float at +0x244 of the vehicle fire object; scripts pass 10000.0 right after SET_DISABLE_VEHICLE_PETROL_TANK_FIRES. | third blind reading agrees: _SET_OVERRIDE_VEHICLE_PETROL_TANK_HEALTH"
}
```
