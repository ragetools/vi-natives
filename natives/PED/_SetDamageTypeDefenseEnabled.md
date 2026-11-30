---
ns: PED
aliases: ["_SET_DAMAGE_TYPE_IMMUNITY"]
confidence: rage.tools estimate low
---
## _SET_DAMAGE_TYPE_DEFENSE_ENABLED

```c
// 0xE25769A7AD5DB275
void _SET_DAMAGE_TYPE_DEFENSE_ENABLED(Ped p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6160",
 "calls": 41,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_SET_DAMAGE_TYPE_DEFENSE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Damage-modifier record (144bdd5b0): sets bit1 of the per-damage-type byte +0xE8+type*0xC (type<19); the damage check reads bit1 on the hit ped. Scripts pair it with 0x2C55 and _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE (type 7, 10.0)."
}
```
