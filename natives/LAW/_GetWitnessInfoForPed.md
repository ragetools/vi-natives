---
ns: LAW
aliases: ["GIVE_PLAYER_RAGDOLL_CONTROL", "_GET_WORLD_EVENT_INFO_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_WITNESS_INFO_FOR_PED

```c
// 0xC10B2518DEDEC47C
void _GET_WITNESS_INFO_FOR_PED(Ped p0, Any* info);
```

## Parameters
* **p0**:
* **info**:

## Research
```json
{
 "rva": "0x03E88B70",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Resolves the ped's player-info, finds a pooled object and copies position, ids and flag bits into an out struct; scripts read an int field back. Subject is a guess. | third blind reading agrees: _GET_WITNESS_INFO_FOR_PED",
 "scripthook_vi_guess": "GIVE_PLAYER_RAGDOLL_CONTROL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
