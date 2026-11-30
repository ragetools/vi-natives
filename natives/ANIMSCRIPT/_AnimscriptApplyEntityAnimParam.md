---
ns: ANIMSCRIPT
aliases: ["_SET_ENTITY_ANIM_PARAM"]
confidence: rage.tools exe-ghidra-medium
---
## _ANIMSCRIPT_APPLY_ENTITY_ANIM_PARAM

```c
// 0x433592D1FAC6828F
BOOL _ANIMSCRIPT_APPLY_ENTITY_ANIM_PARAM(Hash p0, Any p1, Any p2, Any p3, Any p4, BOOL p5, Any* p6);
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
 "evidence": "144f950e0 dispatches on a command joaat (SetScalar/SetPosition/SetScale/SetDirection) on the entity anim-parameter component; ANIMSCRIPT_ prefix and Apply keep this sorted block ascending before _ANIMSCRIPT_GET_PED_BREATH_PHASE"
}
```
