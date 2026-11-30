---
ns: PED
aliases: ["_SET_PED_FORCED_REACTION_FLAG"]
confidence: rage.tools estimate low
---
## _SET_SCRIPT_FORCED_REACTION_FLAG

```c
// 0x3AC3AA15CAAC2F42
void _SET_SCRIPT_FORCED_REACTION_FLAG(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDB630",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SET_SCRIPT_FORCED_REACTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdf570: one-way OR of bit 0x20 into byte +0xe6d of ped component 0x25 (FUN_144fa1860). Called right after SET_ENTITY_HEALTH(ped,0) and when a ped is hit by ammo_special_stun; the flag's meaning is a guess."
}
```
