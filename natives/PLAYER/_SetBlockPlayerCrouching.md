---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_BLOCK_PLAYER_CROUCHING

```c
// 0x1F25C3E7BBDD3228
void _SET_BLOCK_PLAYER_CROUCHING(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C123C0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_BLOCK_PLAYER_CROUCHING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, BOOL) -> 143c28770: as 0xE640, bit 3 of the +0x1068 object +0x10 flags; reset value 0; action guessed"
}
```
