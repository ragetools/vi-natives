---
ns: MISC
aliases: ["_IS_AREA_SYSTEM_ACTIVE"]
confidence: rage.tools estimate low
---
## _IS_ENGINE_STATE_FLAG_SET

```c
// 0xE77C20FCE7C8AA9F
BOOL _IS_ENGINE_STATE_FLAG_SET();
```

## Return value

## Research
```json
{
 "rva": "0x03C0D7D0",
 "calls": 275,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_ENGINE_STATE_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> bit 0 of byte [DAT_14aae3b70 + 0x100], a global read by ~60 engine functions. 275 calls in gamemodes, shootingrange and heist scripts that branch on it (return 1 when set). What the flag means is unread."
}
```
