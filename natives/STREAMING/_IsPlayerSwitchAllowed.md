---
ns: STREAMING
confidence: rage.tools estimate low
---
## _IS_PLAYER_SWITCH_ALLOWED

```c
// 0x46FD9602CCD0A14E
BOOL _IS_PLAYER_SWITCH_ALLOWED();
```

## Return value

## Research
```json
{
 "rva": "0x0445FDB0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_IS_PLAYER_SWITCH_ALLOWED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool byte DAT_14aa552d0; scripts move the partner perschar to the player when true and gamemodes waits on it; sorts IS_PED_USING_THIS_SCENARIO..IS_PLAYER_SWITCH_IN_PROGRESS; meaning guessed"
}
```
