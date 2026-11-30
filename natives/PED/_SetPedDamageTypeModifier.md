---
ns: PED
aliases: ["_SET_DAMAGE_TYPE_MULTIPLIER_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_DAMAGE_TYPE_MODIFIER

```c
// 0x3E81CFC1C0233E07
void _SET_PED_DAMAGE_TYPE_MODIFIER(Ped p0, int damage_type, float modifier);
```

## Parameters
* **p0**:
* **damage_type**:
* **modifier**:

## Research
```json
{
 "rva": "0x04BD62E0",
 "calls": 184,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Stores a float at +0xe4 of the 12-byte entry [damage_type<0x13] in the ped health-config block; scripts pass 2.0, 0.15 for type 4 near headshot multiplier calls. A per-damage-type scale. | third blind reading agrees: _SET_DEFENSE_MODIFIER_FOR_DAMAGE_TYPE"
}
```
