---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IS_GAME_SETTING_ENABLED

```c
// 0xAF1BDB6B235E0019
BOOL _GET_IS_GAME_SETTING_ENABLED();
```

## Return value

## Research
```json
{
 "rva": "0x044BE950",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_IS_GAME_SETTING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_145e53650: byte +0x375 of the user settings object (vfunc +0x48 of DAT_14aad3ce0+8, the profile settings source); gamemodes.story000 returns early when false. Which option it is is unknown."
}
```
