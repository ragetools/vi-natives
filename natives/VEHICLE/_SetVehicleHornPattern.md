---
ns: VEHICLE
aliases: ["_PLAY_VEHICLE_HORN_PATTERN"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_VEHICLE_HORN_PATTERN

```c
// 0x78E49D9AE5D899D9
void _SET_VEHICLE_HORN_PATTERN(Vehicle p0, Hash p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C5A0",
 "calls": 44,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144aa58d0(veh,hash,0) plays a named horn pattern (140520fa0(veh,hash,2,0)); script literals 'aggressive', 'DEFAULT', 'Urgent', 'blip'; same core as the duration form; renamed to sort inside SET_PED_DROPS..SET_VEHICLE_LIVERY"
}
```
