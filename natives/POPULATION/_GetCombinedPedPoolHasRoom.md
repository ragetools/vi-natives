---
ns: POPULATION
aliases: ["_GET_CLEAR_TO_CREATE_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_COMBINED_PED_POOL_HAS_ROOM

```c
// 0x1F6B8D1CC1523151
BOOL _GET_COMBINED_PED_POOL_HAS_ROOM();
```

## Return value

## Research
```json
{
 "rva": "0x044FED70",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "POPULATION::_GET_COMBINED_PED_POOL_HAS_ROOM",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141642a60 returns (DAT_14a4aca50 + [DAT_14a922f10+0x64] + 1) < 101, a 100-entity budget check; scripts AND it with _GET_IS_ROOM_IN_PED_POOLS before spawning"
}
```
