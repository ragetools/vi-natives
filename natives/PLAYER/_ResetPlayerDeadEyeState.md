---
ns: PLAYER
aliases: ["_RESET_PROP_VISIBILITY_GROUPS"]
confidence: rage.tools estimate low
---
## _RESET_PLAYER_DEAD_EYE_STATE

```c
// 0xC1757ADC574E9000
void _RESET_PLAYER_DEAD_EYE_STATE();
```

## Research
```json
{
 "rva": "0x03C11F20",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_DEAD_EYE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "No args: thunk 1423d2770 sets byte +0x2c = 1 in every 0x30-byte record of DAT_147528990 (count DAT_14752898c), same module as 0xC463. One call beside _ANIMPOSTFX_STOP_STACKHASH_POSTFX(player_bullettime) and SET_TIME_SCALE(1.0)."
}
```
