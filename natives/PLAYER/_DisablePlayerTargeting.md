---
ns: PLAYER
confidence: rage.tools estimate low
---
## _DISABLE_PLAYER_TARGETING

```c
// 0x3F7352F891FCAF8B
void _DISABLE_PLAYER_TARGETING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CDA780",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_DISABLE_PLAYER_TARGETING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): thunk 0x1441f9e60 finds the system keyed 0xc13ab22c and calls 0x14100abf0, which passes (bool, 0) to vfunc +8 of each listener; scripts mostly pass 1; follows the earlier estimate; after DECOR_REMOVE in the same lock block, so a D name"
}
```
