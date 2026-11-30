---
ns: PED
aliases: ["_GET_PED_KNOCKOUT_SOURCE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_KILLER

```c
// 0x1A1EA23ED253F291
Entity _GET_PED_KILLER(Entity p0, Hash* weaponHash);
```

## Parameters
* **p0**:
* **weaponHash**:

## Return value

## Research
```json
{
 "rva": "0x04BCD040",
 "calls": 53,
 "arg_cells": 3,
 "return_cells": 2,
 "evidence": "For a ped/vehicle/object reads the damage record shared with _FORCE_PED_DEATH (source entity + weapon hash out), maps a vehicle source to its driver; scripts check result == PLAYER_PED_ID and weapon != unarmed after the ped is inactive. | third blind reading agrees: _GET_PED_KILLER"
}
```
