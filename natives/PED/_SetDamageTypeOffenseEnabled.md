---
ns: PED
aliases: ["_SET_DAMAGE_TYPE_ENABLED_FOR_PED"]
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_OFFENSE_ENABLED

```c
// 0x2C5522121E4C41F8
void _SET_DAMAGE_TYPE_OFFENSE_ENABLED(Ped p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD61E0",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_OFFENSE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Same per-damage-type table as 0xE257 (+0xE8+type*0xC, type<19) but sets bit0, which the damage check reads on the attacking entity. Scripts set it beside accuracy profiles and _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE."
}
```
