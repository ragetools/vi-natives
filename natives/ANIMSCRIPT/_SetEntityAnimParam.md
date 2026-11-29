---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _SET_ENTITY_ANIM_PARAM

```c
// 0x433592D1FAC6828F
BOOL _SET_ENTITY_ANIM_PARAM(unsigned int p0, Any* p1, Any p2, Any* p3, Any p4, BOOL p5, Any p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03182750",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "0x144f950e0(cmd, ids[], values[], entityRef): accepts 3 entity class ids, takes the entity's anim-parameter component, dispatches on cmd joaat: SetScalar 0xE6002910 (key 0x2DEEFADD<<32|id, float), SetPosition 0x6192D52E, SetScale 0xF0CD47EC, SetDirection 0xB0776B7D (normalised xyz), SetOrientation 0x79EE6EB6 (normalised quaternion); returns 1 when applied. Command names recovered by joaat. Script wrapper func_0A4B28(entity, id, value) uses SetScalar"
}
```
