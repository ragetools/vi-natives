---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_CONTEXT_NAME

```c
// 0x9D082B7562BFD308
void _SET_PLAYER_ACTION_POINT_CONTEXT_NAME(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045073F0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_CONTEXT_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group,string) -> FUN_1445116d0: CPlayerActionGroup (FUN_140fe7230, class 0x6FB75677), string copied into command vtable 0x146625d20 queued by FUN_1436d9160; string built by 0x2383CE86E9D52467; sits between w10 POINT_CHARACTER_VOICE and POINT_DIALOGUE_CONTEXT"
}
```
