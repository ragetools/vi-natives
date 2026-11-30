---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_FORCE_PLAYER_CHEAT_FLAG

```c
// 0x080FFE81EDA3499E
void _SET_FORCE_PLAYER_CHEAT_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E905E0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_FORCE_PLAYER_CHEAT_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "143e96430 toggles bit 5 of the same obfuscated player-info byte +0x10a that 0xFC2F uses for bit 4; set on and off from the story000 cheat dispatcher only; which cheat is unread"
}
```
