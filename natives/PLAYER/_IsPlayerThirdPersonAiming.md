---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PLAYER_THIRD_PERSON_AIMING

```c
// 0xFC9DAA97C5BAA3B1
BOOL _IS_PLAYER_THIRD_PERSON_AIMING();
```

## Return value

## Research
```json
{
 "rva": "0x045034B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_THIRD_PERSON_AIMING",
 "estimate_confidence": "low",
 "estimate_evidence": "true when global object DAT_149276d20 or DAT_149276d48 exists with byte +0x10 set; one gamemodes site combines it with _IS_OEM_CONSOLE_MODE for a struct flag; the aiming reading is a guess"
}
```
