---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _IS_SWITCH_ALT_STAGE_WAITING

```c
// 0x9BBE0965B5E99A20
BOOL _IS_SWITCH_ALT_STAGE_WAITING();
```

## Return value

## Research
```json
{
 "rva": "0x044603A0",
 "calls": 12,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "UNKNOWN::_IS_SWITCH_ALT_STAGE_WAITING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: only when a switch is in progress and its type is 4 (1476d4a40) runs 14265cfd0, which tests the type-4 manager's active byte, a state and flag 4; bracket unordered; meaning of the test unknown; sorts after _IS_SCENARIO_POINT_FLAG_SET"
}
```
