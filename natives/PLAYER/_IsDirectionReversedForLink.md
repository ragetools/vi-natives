---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_DIRECTION_REVERSED_FOR_LINK

```c
// 0x98DD4F2C716723DD
BOOL _IS_DIRECTION_REVERSED_FOR_LINK(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_DIRECTION_REVERSED_FOR_LINK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (list, index) -> bool: FUN_144515cf0 bounds list < DAT_14a951d10 and index < the list u16 count, returns byte +0x19 of DAT_14a951d08[list][index]; the script uses it as the flag of a heading built from atan2, hence direction"
}
```
