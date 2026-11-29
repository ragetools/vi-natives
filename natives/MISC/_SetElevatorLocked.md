---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ELEVATOR_LOCKED

```c
// 0xC40C9383829F8F61
void _SET_ELEVATOR_LOCKED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A670",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_ELEVATOR_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1cc90: elevator definition override record (1403446e0 lookup, written by 142c11970 into DAT_149eddd68/70, the record 0xBB64 writes byte 2 of): byte 0 = bool, bytes 1..2 = 0, int = -1; scripts toggle 1/0 on one elevator; LOCKED is a guess"
}
```
