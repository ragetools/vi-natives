---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_BLOCK_PLAYER_CLIMBING

```c
// 0xE6402D985973A366
void _SET_BLOCK_PLAYER_CLIMBING(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12370",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_BLOCK_PLAYER_CLIMBING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, BOOL) -> 143c287c0: local player only (1404b0330), component 144da6540 +0x1068 object, bit 2 of +0x10 = BOOL; same family as 0x1F25 (bit 3), 0x9E14 (bit 4), 0xC77B (bit 1); reset code sets this one and 0x1F25 to 0, the others to 1; action guessed"
}
```
