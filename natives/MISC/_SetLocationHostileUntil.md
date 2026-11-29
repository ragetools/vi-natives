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
 "estimate_evidence": "confidence:low: (id, bool, time) -> 141224220(id, 2, bool, time, 1, 1) under lock 147bd6148; story scripts pass the record int and flag +0x69 from _TRY_GET_GUID_RECORD_DATA with GET_GAME_TIMER()+delay, then 0x664F with flag +0x68; the id is the record's compound (+0x64) per _IS_ENTITY_ALLOWED_BY_GUID; words guessed"
}
```
