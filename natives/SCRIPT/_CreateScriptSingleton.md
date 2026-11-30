---
ns: SCRIPT
aliases: ["_DATABASE_GET_INSTANCE"]
confidence: rage.tools estimate low
---
## _CREATE_SCRIPT_SINGLETON

```c
// 0x48850716AEC19525
Any _CREATE_SCRIPT_SINGLETON();
```

## Return value

## Research
```json
{
 "rva": "0x03CCFFC0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_CREATE_SCRIPT_SINGLETON",
 "estimate_confidence": "low",
 "estimate_evidence": "No args: FUN_145a6fb60 returns (allocating if needed) the engine singleton script object of class 0x0D17D227B48CFB96 or null; scripts cache it in Global_A8 and call .Check(p0). Renamed to sort before _CUSTOM_GAMEPLAY_CAM..."
}
```
