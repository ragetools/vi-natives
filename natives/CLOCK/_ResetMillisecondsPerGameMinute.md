---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _RESET_MILLISECONDS_PER_GAME_MINUTE

```c
// 0xD20E6BAF34F4CF18
void _RESET_MILLISECONDS_PER_GAME_MINUTE();
```

## Research
```json
{
 "rva": "0x03CD62D0",
 "calls": 12,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "FUN_1430138d0(5000): the setter _SET_MILLISECONDS_PER_GAME_MINUTE calls (0x143cdd800), writing 0x147f028e4, which GET_MILLISECONDS_PER_GAME_MINUTE returns (0x1403639b0); scripts call it after PAUSE_CLOCK(0,0) at mission cleanup; sorts after _RESET_GAMEPLAY_CAM_HEADING_AND_PITCH"
}
```
