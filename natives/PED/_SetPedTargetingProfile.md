---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_PED_TARGETING_PROFILE

```c
// 0xAAB2F810D2AA2CDC
void _SET_PED_TARGETING_PROFILE(Ped p0, Hash profileHash);
```

## Parameters
* **p0**:
* **profileHash**:

## Research
```json
{
 "rva": "0x03CD8690",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "stores the hash at +0x180c of the ped combat component (also filled by the 0xBE1B preset); scripts set it on the player ped with _SET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER and on a target-priority ped. | third blind reading agrees: _SET_PED_TARGETING_PROFILE"
}
```
