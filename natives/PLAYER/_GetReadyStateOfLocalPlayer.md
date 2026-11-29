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
 "estimate_evidence": "confidence:low: () -> 0/3/0x12: FUN_144516a10 returns 0 without a local player (DAT_14ab56e38) or when FUN_143d5e010 holds, 3 when its component FUN_145226dc0 is missing or FUN_1439a6a70(+0x680) == 0, else 0x12; shared.cs boxes it into a UI field when the field hash is 0x451E6F23; meaning unknown"
}
```
