---
ns: WEAPON
confidence: rage.tools estimate low
---
## _IS_WEAPON_A_TOOL

```c
// 0xB83C8C83636098C5
BOOL _IS_WEAPON_A_TOOL(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8AF50",
 "calls": 59,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "WEAPON::_IS_WEAPON_A_TOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "Weapon item tag word +0x8c sign bit; scripts list it with binoculars, camera, fishing rod as non-weapon held items and as its own category beside IS_WEAPON_A_GUN and IS_WEAPON_MELEE_WEAPON."
}
```
