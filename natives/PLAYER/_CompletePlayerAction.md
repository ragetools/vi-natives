---
ns: PLAYER
confidence: rage.tools estimate low
---
## _COMPLETE_PLAYER_ACTION

```c
// 0xB9A521A73F697B8F
void _COMPLETE_PLAYER_ACTION(int p0);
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
 "estimate": "PLAYER::_COMPLETE_PLAYER_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "duplicate,confidence:low: (player action): CPlayerAction handle (FUN_1409e4c30) -> FUN_1436d9000 queues command hash 0xAB7F7A6D on the library DAT_14a9b3e18; scripts call it after 0x5CFF (child bit-2 setter) when 0x3960C73EA0A64600 is false; sorts after _CLEAR_PLAYER_INTERACTIVE_FOCUS; verb guessed"
}
```
