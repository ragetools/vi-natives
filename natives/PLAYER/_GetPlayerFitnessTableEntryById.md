---
ns: PLAYER
aliases: ["_GET_PLAYER_EVENT_TIMED_ENTRY"]
confidence: rage.tools estimate low
---
## _GET_PLAYER_FITNESS_TABLE_ENTRY_BY_ID

```c
// 0x27BFC989DE9F7B5B
Any _GET_PLAYER_FITNESS_TABLE_ENTRY_BY_ID(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04500D90",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_FITNESS_TABLE_ENTRY_BY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b313b0: 0x149E24FD8 character record, linear search of its +0x5c/+0x60 list (stride 0x18) for id; default 0x149e24e18 shared with 0x2F989D70; scripts read +0x10/+0x14 of the 3-cell record"
}
```
