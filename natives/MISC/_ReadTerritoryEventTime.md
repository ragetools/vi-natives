---
ns: MISC
confidence: rage.tools estimate low
---
## _READ_TERRITORY_EVENT_TIME

```c
// 0xE96C16314B175F9B
int _READ_TERRITORY_EVENT_TIME(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C10160",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_READ_TERRITORY_EVENT_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int, hash, hash) -> int: linear search of 16-byte records (DAT_147bd1c5c count, DAT_147bd1c60, beside the compound table DAT_147bd1b90) for (a,b,c), returns [3] or -1; callers compare GET_GAME_TIMER() - result > 240000; must sort after QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS, before _REGISTER_ENTITY_EVENT_HANDLER"
}
```
