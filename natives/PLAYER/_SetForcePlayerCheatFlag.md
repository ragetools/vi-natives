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
 "estimate_evidence": "confidence:low: (player, bool) -> void: 143e96430 toggles bit 5 of the same obfuscated player-info byte +0x10a as 0xFC2F (bit 4); set on and off from the story000 cheat dispatcher (cheat 0xFB44E82B); effect unread; between 0x8A9E and 0xD41C"
}
```
