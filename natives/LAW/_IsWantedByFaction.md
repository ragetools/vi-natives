---
ns: LAW
confidence: rage.tools exe-ghidra-consensus
---
## _IS_WANTED_BY_FACTION

```c
// 0xF700889224CEC3F4
BOOL _IS_WANTED_BY_FACTION(Ped p0, Hash faction, BOOL p2);
```

## Parameters
* **p0**:
* **faction**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8C750",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "1409ddf10 finds the law record of (ped, faction), 1452fb8a0 checks its incident; scripts pass PLAYER_PED_ID with Hash(\"law\") or _GET_ENTITY_FACTION of a tagged ped | blind second reading: _IS_PED_WANTED_BY_FACTION"
}
```
