---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _RESET_SCRIPTED_PLAYER_MOVE_SPEED_MULTIPLIER

```c
// 0x4670BDA1B8A2937B
void _RESET_SCRIPTED_PLAYER_MOVE_SPEED_MULTIPLIER();
```

## Research
```json
{
 "rva": "0x044C2610",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "() -> FUN_1444f1400: DAT_146d31440 = -1.0f, DAT_146d31444 = 1, the pair 0x80F03F9F84F9BF26 sets (the only other writer, FUN_1444ed960); read in FUN_140fdc440, the local player's (DAT_14ab56e38) move speed computation, where a value > 0 multiplies the speed; called in cleanup of billionairewheelchairescape beside 0x80F0(0,0)"
}
```
