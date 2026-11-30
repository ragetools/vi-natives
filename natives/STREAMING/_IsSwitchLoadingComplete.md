---
ns: STREAMING
aliases: ["_IS_SWITCH_ALT_STAGE_WAITING"]
confidence: rage.tools estimate low
---
## _IS_SWITCH_LOADING_COMPLETE

```c
// 0x9BBE0965B5E99A20
BOOL _IS_SWITCH_LOADING_COMPLETE();
```

## Return value

## Research
```json
{
 "rva": "0x044603A0",
 "calls": 12,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_IS_SWITCH_LOADING_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "True only while a player switch of type 4 runs (1476d4a40), its state byte is 1, sub-state 4 with flag 4 and all 0x5f ready bits set; scripts wait on it before continuing after a switch"
}
```
