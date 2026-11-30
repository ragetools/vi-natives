---
ns: PED
aliases: ["_SET_CAN_PED_FILTER_DAMAGE_TYPES"]
confidence: rage.tools estimate low
---
## _SET_ALLOW_HEALTH_PRESET_OVERRIDE

```c
// 0x88C196C67D49FB05
void _SET_ALLOW_HEALTH_PRESET_OVERRIDE(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDD250",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_ALLOW_HEALTH_PRESET_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144bdd6b0: ped damage-modifier record (shared with _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE) +0x1c8 = toggle, the enable byte after the bit mask 0x97A0 edits; scripts set it with config flags and the 0x84A3 profile hash, clear it with 0"
}
```
