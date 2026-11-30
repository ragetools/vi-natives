---
ns: MISC
aliases: ["_IS_FIRE_SPREAD_ENABLED"]
confidence: rage.tools estimate low
---
## _IS_FIRST_GAME_SESSION

```c
// 0x16EB5DC7B31C08F6
BOOL _IS_FIRST_GAME_SESSION();
```

## Return value

## Research
```json
{
 "rva": "0x03C0EB60",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_FIRST_GAME_SESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> !DAT_1492c7428, a byte set to 1 by 1429df490. Its one caller, a telemetry routine after _GET_CURRENT_GAME_MODE_HASH/_TELEMETRY_SET_GAME_MODE, picks the second of four hashes when true. Meaning unread; name a guess."
}
```
