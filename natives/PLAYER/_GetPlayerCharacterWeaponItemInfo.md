---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_WEAPON_ITEM_INFO

```c
// 0xB6A912351184D06A
BOOL _GET_PLAYER_CHARACTER_WEAPON_ITEM_INFO(unsigned int p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E86E00",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_WEAPON_ITEM_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (character hash, 3 out ptrs) -> bool via 143eb0600; literal 0xd058819f player_lucia"
}
```
