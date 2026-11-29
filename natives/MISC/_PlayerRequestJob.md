---
ns: MISC
confidence: rage.tools estimate low
---
## _PLAYER_REQUEST_JOB

```c
// 0x9A57564FCCB72942
BOOL _PLAYER_REQUEST_JOB(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8EA70",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_PLAYER_REQUEST_JOB",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (0 or 1) -> bool: 1459e0d60 -> 141cbb980 picks one of two job objects (0x1478b2700 / 0x1478b2718), and unless it is already queued (state 1) stores the mode and pushes it on the 24-entry ring at 0x1478ccca0 (141bfa970); nothing names the job, the name is a placeholder"
}
```
