---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_BARRED_DOOR

```c
// 0x6412EED4713A26E5
BOOL _IS_BARRED_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD39C0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_BARRED_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "Door record lookup (140686700), returns (flags+0x34 & 0x200400)==0x400; heist script tests it on a door from _GET_DOOR_FROM_HASH before proceeding; sibling of the other IS_<adj>_DOOR flag tests; adjective guessed"
}
```
