---
ns: SCRIPT
aliases: ["_REVOKE_SCRIPT_PED_REQUEST"]
confidence: rage.tools estimate low
---
## _REVOKE_SCRIPT_STATE_REQUEST

```c
// 0xB715BE854CEFEE53
void _REVOKE_SCRIPT_STATE_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD57A0",
 "calls": 199,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_REVOKE_SCRIPT_STATE_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(key hash) -> 141dc5300(DAT_14a9ec928, category 0, key): removes the per-thread hold that 0x72B00F2F7F2ACB0B adds; 199 calls with the script's own hash behind a flag bit; category meaning unknown"
}
```
