---
ns: PLAYER
aliases: ["_COMPLETE_PLAYER_ACTION"]
confidence: rage.tools estimate low
---
## _CLOSE_HELD_INTERACTION

```c
// 0xB9A521A73F697B8F
void _CLOSE_HELD_INTERACTION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FD220",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_CLOSE_HELD_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "(interaction): CPlayerAction handle -> queues {handle, command 0xAB7F7A6D, 1} on library +0x6F90; called right after _HOLD_INTERACTION (0x5CFF) when the interaction is active; command hash unresolved, verb guessed"
}
```
