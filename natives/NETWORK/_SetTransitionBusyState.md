---
ns: NETWORK
confidence: rage.tools estimate low
---
## _SET_TRANSITION_BUSY_STATE

```c
// 0xA8A34E5AC8A36D95
void _SET_TRANSITION_BUSY_STATE(BOOL p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C17AD0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "NETWORK::_SET_TRANSITION_BUSY_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, int): the handler takes the lock and returns, both arguments unused (stubbed in this build); gamemodes calls it (0,0)/(1,0) beside BUSYSPINNER_OFF/IS_ON and (bool,1) on another path; the name is the earlier estimate and nothing in the code supports it"
}
```
