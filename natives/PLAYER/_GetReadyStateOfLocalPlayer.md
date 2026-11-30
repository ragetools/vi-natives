---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_READY_STATE_OF_LOCAL_PLAYER

```c
// 0xE8EB16D7A1645CA2
BOOL _GET_READY_STATE_OF_LOCAL_PLAYER();
```

## Return value

## Research
```json
{
 "rva": "0x045016A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_READY_STATE_OF_LOCAL_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144516a10: 0 without a local player or when the session check holds, 3 when the player's component is missing or its +0x680 state is 0, else 0x12; shared.cs returns it as one field value"
}
```
