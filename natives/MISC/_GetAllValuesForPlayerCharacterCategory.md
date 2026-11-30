---
ns: MISC
aliases: ["_GET_ALL_UNLOCKED_HASHES_FOR_PLAYER_CHARACTER"]
confidence: rage.tools estimate low
---
## _GET_ALL_VALUES_FOR_PLAYER_CHARACTER_CATEGORY

```c
// 0x2A61DAEA1893CA35
BOOL _GET_ALL_VALUES_FOR_PLAYER_CHARACTER_CATEGORY(int p0, int p1, Any* p2);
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
 "estimate": "MISC::_GET_ALL_VALUES_FOR_PLAYER_CHARACTER_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "(character hash e.g. player_lucia, category hash 0x487504D8/0x26958CF0, &HashString[]) -> bool; binary-searches the player-character table 14ab569c8 by character then category and copies up to 31 hashes into the array."
}
```
