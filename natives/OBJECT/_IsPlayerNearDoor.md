---
ns: OBJECT
confidence: rage.tools estimate low
---
## _IS_PLAYER_NEAR_DOOR

```c
// 0xAFA6B4522B4C26F0
BOOL _IS_PLAYER_NEAR_DOOR(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD47B0",
 "calls": 18,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_PLAYER_NEAR_DOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: door record (FUN_140686700) byte +0x36 bit 4 (flag bit 20 of +0x34); scripts close a door (_SET_DOOR_OPEN_RATIO 0) only when it is not closed and neither this nor 0xB6A9 (bit 21) is set; who sets the bit is not read"
}
```
