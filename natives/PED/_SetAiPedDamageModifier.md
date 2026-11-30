---
ns: PED
aliases: ["_SET_PED_BEHAVIOUR_SCALE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_AI_PED_DAMAGE_MODIFIER

```c
// 0xF14EF1058EFF53D6
void _SET_AI_PED_DAMAGE_MODIFIER(Ped p0, float modifier);
```

## Parameters
* **p0**:
* **modifier**:

## Research
```json
{
 "rva": "0x04BDBBF0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_144bdf250 writes the float at +0x20 of the ped damage/health config record (shared with _SET_PED_HEALTH_CONFIG and the damage modifier setters). Scripts pass 0, 0.1 or 1.0 before combat tasks on enemies. | third blind reading agrees: _SET_PED_DAMAGE_MODIFIER"
}
```
