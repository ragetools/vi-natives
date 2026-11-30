---
ns: PED
aliases: ["_SET_PED_MELEE_SPECIAL_MOVE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_MELEE_MOVESET

```c
// 0x68915BF02FAFDE5E
void _SET_PED_MELEE_MOVESET(Ped p0, Hash moveset, int flags);
```

## Parameters
* **p0**:
* **moveset**:
* **flags**:

## Research
```json
{
 "rva": "0x04BD9D10",
 "calls": 58,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Creates melee component 0x2002a if absent, applies hash with flags (f&0x1b|4) via FUN_1437b01b0, dirty bit 0x20. Scripts set it on the player (flags 0) and on brawlers right after _SET_PED_BRAWLING_STYLE. | third blind reading agrees: _SET_PED_MELEE_MOVESET_OVERRIDE"
}
```
