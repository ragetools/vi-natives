---
ns: VEHICLE
aliases: ["_TRIGGER_INTERIOR_LIGHT_AT_COORD"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _TRIGGER_LOCALIZED_DIRT_AT_COORD

```c
// 0xB9B374CC2F030170
void _TRIGGER_LOCALIZED_DIRT_AT_COORD(Vehicle p0, Vector3 coords, float radius, BOOL worldCoords);
```

## Parameters
* **p0**:
* **coords**:
* **radius**:
* **worldCoords**:

## Research
```json
{
 "rva": "0x04A96390",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "Dirt component (SharedBy19_GetVehicleDirtLevel): sets dirt layer 2 to 1.0 via the SET_VEHICLE_DIRT_LEVEL helper and stores the point at +0x164 (world->local when bool set). Accident script applies it at a ped's coords, radius 10. | adjudicated (A)"
}
```
