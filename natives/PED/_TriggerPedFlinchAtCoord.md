---
ns: PED
aliases: ["_TRIGGER_PED_REACTION_AT_COORD"]
confidence: rage.tools exe-ghidra-consensus
---
## _TRIGGER_PED_FLINCH_AT_COORD

```c
// 0x7021A23EF6E8E590
void _TRIGGER_PED_FLINCH_AT_COORD(Ped p0, Vector3 coords, int type);
```

## Parameters
* **p0**:
* **coords**:
* **type**:

## Research
```json
{
 "rva": "0x04BDC680",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "FUN_144bddd80 computes the heading from the ped's matrix to the coord, randomises it for types <6 except 2..4, and passes {angle,type} on to code shared with _TOGGLE_PLAYER_PED_FLINCH. Called on two tagged peds with type 0. | blind second reading: _TRIGGER_PED_FLINCH_FROM_COORDS"
}
```
