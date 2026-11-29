---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _PLAY_VEHICLE_HORN_PATTERN

```c
// 0x78E49D9AE5D899D9
void _PLAY_VEHICLE_HORN_PATTERN(Entity p0, unsigned int p1);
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
 "evidence": "(veh,hash pattern): 144aa58d0(veh,hash,0) plays a horn pattern (140520fa0(veh,hash,2,0)); literals 'aggressive', 'DEFAULT', 'Urgent', 'blip'; must sort after 0x7301"
}
```
