---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_LIGHTS_RANGE_FOR_ENTITY

```c
// 0x448FEFF7E78952C7
void _SET_LIGHTS_RANGE_FOR_ENTITY(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15620",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, float): FUN_143c24c30 -> FUN_143c24c90 writes +0xc of every light record (component FUN_145162130, list +0x30 count +0x2c, FUN_1407c11b0); the shipped _SET_LIGHTS_INTENSITY_FOR_ENTITY (53A8) writes +0x2c of the same records; scripts pass 50.0 next to intensity 100 on vehicle headlights, and a value for a weapon flashlight; range is the likely field, not proven"
}
```
