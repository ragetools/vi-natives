---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _REGISTER_INTERACTION_GROUP

```c
// 0x4C941FA2C85614FE
int _REGISTER_INTERACTION_GROUP(unsigned int p0, Vector3 p1, Entity p2, Vector3 p3, BOOL p4, BOOL p5, int p6, BOOL p7, BOOL p8);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:

## Return value

## Research
```json
{
 "rva": "0x04504DD0",
 "calls": 1783,
 "arg_cells": 12,
 "return_cells": 1,
 "evidence": "(definition hash, Vector3, Vector3, entity, ..., bools) -> id: FUN_144513e70 instantiates the definition (0xAF7C55A7 x693, 0x797C52B2 x464) from library DAT_14a9b3e18 (FUN_1436d4920) at an entity or position, sets +0x148 bit 0, registers a script handle at +0x150 and one at +0x248 of every child (+0x24c = calling thread); scripts fetch children with 0xE6BEECFB/0xA484B343 and free it with 0xD00BBC0"
}
```
