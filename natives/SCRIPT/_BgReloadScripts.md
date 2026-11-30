---
ns: SCRIPT
aliases: ["_0x05E7E4A941827EB3"]
confidence: rage.tools estimate low
---
## _BG_RELOAD_SCRIPTS

```c
// 0x05E7E4A941827EB3
void _BG_RELOAD_SCRIPTS();
```

## Research
```json
{
 "rva": "0x04BF2550",
 "calls": 0,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_BG_RELOAD_SCRIPTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Acts on the BG script manager 0x14aae3b18: shuts current set (mode 8), copies settings, marks it pending (+0x30=1) and issues a new request (FUN_142f590a0); sits between BG_IS_EXITFLAG_SET and BG_SET_EXITFLAG_RESPONSE"
}
```
