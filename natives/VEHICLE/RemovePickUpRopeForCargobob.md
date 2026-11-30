---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## REMOVE_PICK_UP_ROPE_FOR_CARGOBOB

```c
// 0xB556764C21EF8306
void REMOVE_PICK_UP_ROPE_FOR_CARGOBOB(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8CFA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "GTA V (Vehicle cargobob) -> void, not taken, sorts REMOVE_ALL_PROJECTILES_OF_TYPE..REMOVE_VEHICLE_ASSET; code: vehicle type +0xFA 5..6 (heli) and archetype +0x412 bit 0, then 14388d370 destroys the attachment component's rope +0xd8 (14099e0a0) and clears the active bit +0x121 bit 2; 0xA8BD does the same without the archetype check"
}
```
