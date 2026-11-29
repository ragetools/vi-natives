---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_PLAYER_CHARACTER_IS_SWITCHING

```c
// 0xDDDB538E4C474272
BOOL _GET_PLAYER_CHARACTER_IS_SWITCHING();
```

## Return value

## Research
```json
{
 "rva": "0x03E86CF0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_PLAYER_CHARACTER_IS_SWITCHING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: returns byte 0x1498f84a8; gamemodes checks it for PLAYER_PED_ID beside IS_FIRST_PERSON_CAMERA_ACTIVE"
}
```
