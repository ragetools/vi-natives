---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_EVENT_TIMED_ENTRY

```c
// 0x27BFC989DE9F7B5B
Any _GET_PLAYER_EVENT_TIMED_ENTRY(int p0, int p1, Any* p2);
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
 "estimate": "PLAYER::_GET_PLAYER_EVENT_TIMED_ENTRY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int, &found) -> pointer to a 3-cell record: FUN_144517240 searches with FUN_142b313b0 and falls back to DAT_149e24e18, the default the timed-entry getter 0x2F989D7004B07C3F uses; scripts read bytes 20.. of it near GET_CLOCK_* and _GET_PERSCHAR_MODEL_NAME; sorts between 0xA558 and 0x2F98 of the same table"
}
```
