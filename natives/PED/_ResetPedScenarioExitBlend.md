---
ns: PED
aliases: ["_RESET_PED_SCALAR_OVERRIDE"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_PED_SCENARIO_EXIT_BLEND

```c
// 0x102CF7460E47B459
void _RESET_PED_SCENARIO_EXIT_BLEND(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04469FD0",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "ped component slot 0x39 (shared with SET_PED_SHOULD_PLAY_*_SCENARIO_EXIT): writes +0x12c = 1.0 and clears bit0 of +0x130; reset twin of setter 0x58A5 (float, sets the bit); hostage scripts set -1.0 or reset; field meaning guessed | blind second reading: _RESET_PED_SCENARIO_EXIT_BLEND",
 "scripthook_vi_guess": "SET_AI_WEAPON_DAMAGE_MODIFIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
