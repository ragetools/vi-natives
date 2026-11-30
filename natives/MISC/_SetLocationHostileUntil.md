---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_LOCATION_HOSTILE_UNTIL

```c
// 0x2FD5AD18F566B6A4
void _SET_LOCATION_HOSTILE_UNTIL(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A903F0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_LOCATION_HOSTILE_UNTIL",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, bool, time) -> 141224220(id, kind 2, bool, time, 1, 1) under lock 147bd6148, a hashed (id,kind,flag) timer map; story scripts pass a record id and flag with GET_GAME_TIMER()+20000; words guessed"
}
```
