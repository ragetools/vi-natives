---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_EVENT_GROUP_SUBJECT_CHARACTERS

```c
// 0xFC0CDB7461436D3E
void _SET_EVENT_GROUP_SUBJECT_CHARACTERS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15030",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_EVENT_GROUP_SUBJECT_CHARACTERS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, byte): thunk_FUN_142afc4c0 -> same group record, byte +8; scripts OR 1 (jason) / 2 (lucia) from _GET_PLAYER_CHARACTER_HASH and _GET_PARTNER_PLAYER_CHARACTER_HASH into the value read by 6FE0 and write it back: a character mask; after AD44, before 4390"
}
```
