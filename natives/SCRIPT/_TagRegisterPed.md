---
ns: SCRIPT
aliases: ["VI_SET_SCRIPT_ENTITY_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_REGISTER_PED

```c
// 0x9C8B8128C3FA0054
BOOL _TAG_REGISTER_PED(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468040",
 "calls": 293,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(nameHash, Ped) -> bool via FUN_144470dd0 into the same manager; call sites pass a ped got from 0x35AC71F2B30D834B, guarded by DOES_ENTITY_EXIST and followed by SET_ENTITY_AS_MISSION_ENTITY; order PED < (81A8) < VEHICLE matches the getters",
 "scripthook_vi_guess": "VI_SET_SCRIPT_ENTITY_BY_NAME",
 "scripthook_vi_confidence": "inferred-high"
}
```
