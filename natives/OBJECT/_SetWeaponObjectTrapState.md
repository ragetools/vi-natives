---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_WEAPON_OBJECT_TRAP_STATE

```c
// 0xF6BA60FB7DFB224A
BOOL _SET_WEAPON_OBJECT_TRAP_STATE(Entity p0, int p1);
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
 "estimate": "OBJECT::_SET_WEAPON_OBJECT_TRAP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, mode 0..2) -> bool: 144a9b1d0: object resolver 14133bbd0, component 14504f550; 0 -> 143b0c010, 1 -> 143b0bf90(comp,0), 2 -> 143b0bf90(comp,1), returns false for other modes or no component; survivalcompoundtrap sets it on spawned objects when a load task completes; must sort after 0x0FFFD"
}
```
