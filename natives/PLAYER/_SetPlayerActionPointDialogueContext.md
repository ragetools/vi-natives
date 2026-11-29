---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_ACTION_POINT_DIALOGUE_CONTEXT

```c
// 0x095E71ED26659C90
void _SET_PLAYER_ACTION_POINT_DIALOGUE_CONTEXT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045074B0",
 "calls": 529,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_ACTION_POINT_DIALOGUE_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (interaction group, hash): command vtable 0x146625CF0 writes group +0xC4; hashes from (law, gender) contexts; unsettled"
}
```
