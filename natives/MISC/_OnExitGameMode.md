---
ns: MISC
confidence: rage.tools estimate low
---
## _ON_EXIT_GAME_MODE

```c
// 0x4D96E0CBD540401B
void _ON_EXIT_GAME_MODE(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0F8C0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_ON_EXIT_GAME_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (pointer to a record) -> 142afea30(DAT_14aae3b70, rec): unless 142afc5c0(rec[0]) holds, appends it to the manager list +0x10c; called from the exit callback of a mode state machine whose update callback calls 0x505C and enter callback 0x46BF; name guessed"
}
```
