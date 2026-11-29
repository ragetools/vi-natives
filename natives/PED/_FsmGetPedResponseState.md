---
ns: PED
confidence: rage.tools estimate low
---
## _FSM_GET_PED_RESPONSE_STATE

```c
// 0x2242CB248FB41555
int _FSM_GET_PED_RESPONSE_STATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCA3D0",
 "calls": 77,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_FSM_GET_PED_RESPONSE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: ped -> hash: response component FUN_144f013e0, current record FUN_144f01450, +0xfb8->+0x38 state object, FUN_140e81c00 name hash; scripts compare with \"Level4\" 0x7E12B7B1, \"escape\" 0xD9DDAA4F; bracket allows only FORCE_S..GET_AB, so the prefix is a stand-in (GET_AI_.. would need _GET_ACCURACY_AGAINST_LOCAL_PLAYER_MODIFIER wrong)"
}
```
