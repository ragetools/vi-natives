---
ns: ENTITY
aliases: ["_SET_ENTITY_INITIAL_VELOCITY"]
confidence: rage.tools exe-behaviour+list
---
## SET_ENTITY_INITIAL_VELOCITY

```c
// 0x7B3970ECBECF5106
void SET_ENTITY_INITIAL_VELOCITY(Entity p0, Vector3 p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C13C60",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "143c27310: physics component 1450bb780, reads the current velocity (144e40a00), returns unless all three are zero and the argument is not all zero, then sets the velocity (1401e3b80 -> collider + vfunc +0x148): the GTA V command's IsZero and non-zero checks then SetVelocity; smuggler scripts pass forward speed after SET_VEHICLE_FORWARD_SPEED; lowest rva of the bracket, so the other 17 sort after I"
}
```
