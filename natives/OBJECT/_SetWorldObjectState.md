---
ns: OBJECT
aliases: ["_SET_WEAPON_OBJECT_TRAP_STATE"]
confidence: rage.tools estimate low
---
## _SET_WORLD_OBJECT_STATE

```c
// 0xF6BA60FB7DFB224A
BOOL _SET_WORLD_OBJECT_STATE(Object p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A95380",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_SET_WORLD_OBJECT_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Object component state machine: 0 resets +0x38 to 0, 1/2 set +0x10 = 0/1 and arm state 1, only while +0x38 < 5 and not broken; returns success. survivalcompoundtrap calls it on spawned trap objects."
}
```
