---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_ALL_UNLOCKED_HASHES_FOR_PLAYER_CHARACTER

```c
// 0x2A61DAEA1893CA35
BOOL _GET_ALL_UNLOCKED_HASHES_FOR_PLAYER_CHARACTER(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E84AF0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_UNLOCKED_HASHES_FOR_PLAYER_CHARACTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int,int,&array) -> bool: 1427c5250 (player-character table family) fills up to 31 hashes into the array; literal 0x26958cf0"
}
```
