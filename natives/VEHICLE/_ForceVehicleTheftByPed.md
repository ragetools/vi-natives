---
ns: VEHICLE
aliases: ["_FREEZE_VEHICLE_RELATIVE_TO_ENTITY"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _FORCE_VEHICLE_THEFT_BY_PED

```c
// 0x2CC5F65D18384C09
void _FORCE_VEHICLE_THEFT_BY_PED(Vehicle p0, Ped p1, BOOL toggle);
```

## Parameters
* **p0**:
* **p1**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A819C0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "Takes vehicle, ped and bool; resolves both refs and acts on the pair. Single call in a steal-car activity passing the player ped and 1 for the target vehicle. Exact effect unknown. | third blind reading agrees: _FORCE_VEHICLE_STOLEN_BY_PED"
}
```
