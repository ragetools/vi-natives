---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_ENTITY_KINEMATIC_TARGET

```c
// 0xEE259D14CBC7301B
void _SET_ENTITY_KINEMATIC_TARGET(Entity p0, Vector3 coords, float qx, float qy, float qz, float qw, int flags);
```

## Parameters
* **p0**:
* **coords**:
* **qx**:
* **qy**:
* **qz**:
* **qw**:
* **flags**:

## Research
```json
{
 "rva": "0x03C14490",
 "calls": 1,
 "arg_cells": 9,
 "return_cells": 0,
 "evidence": "Dynamic entity: gets or adds component 0x25 and builds a transform from the vector and a quaternion of four floats. airportheistfinale calls it on a vehicle just after SET_ENTITY_DYNAMIC(0); 4701 ends it. | third blind reading agrees: _SET_ENTITY_KINEMATIC_TARGET"
}
```
