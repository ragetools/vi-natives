---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REGISTER_TRACKED_CALLBACK

```c
// 0x1B4FFB599E891ED5
void _REGISTER_TRACKED_CALLBACK(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045051A0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_REGISTER_TRACKED_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id, int, delegate) -> void: FUN_14196f130 marks the script heap object and FUN_14196f1b0 appends {id, value, ref count 0, thread id +0x348, delegate} to table 0x147bc4e38 (count 0x147bc4e34); 0x43DE decrements an entry's count by id; one call that returns the id it registered; noun guessed, between _REGISTER_STANDALONE_INTERACTION and 0x0E60"
}
```
