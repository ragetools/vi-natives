---
ns: PLAYER
confidence: rage.tools estimate low
---
## _START_PLAYER_SWITCH_SCENE

```c
// 0x0C6D702E1CFE82CE
BOOL _START_PLAYER_SWITCH_SCENE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045092D0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_START_PLAYER_SWITCH_SCENE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (struct*) -> bool: FUN_14450f5e0 resolves the struct's f_14 hash (FUN_14053eec0) or its 16-byte id at f_4, requires f_18 or f_1C (f_1C = _GET_SCRIPT_AREA_FROM_NAME_HASH result), builds a request (FUN_143b49fa0, kind 4 or 8 by f_0) and queues it on DAT_149e256f0 (FUN_143b443d0); storyhubs, switchscenes, introboatchase; sorts between _SPECIAL_ABILITY_SET_DISABLED and START_PLAYER_TEL"
}
```
