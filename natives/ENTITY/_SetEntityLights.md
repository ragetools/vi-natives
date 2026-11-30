---
ns: ENTITY
aliases: ["_SET_ENTITY_LIGHTS_ENABLED"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_ENTITY_LIGHTS

```c
// 0xE2F865451423ED79
void _SET_ENTITY_LIGHTS(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14580",
 "calls": 207,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Callee writes bit 7 of entity +0xb0 from the BOOL; scripts toggle it on vehicles next to SET_VEHICLE_ENGINE_ON/SEARCHLIGHT. GTA V official SET_ENTITY_LIGHTS(Entity, BOOL) is the only unused official in the window with the exact 3-cell count."
}
```
