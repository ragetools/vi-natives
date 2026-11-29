---
ns: PED
confidence: rage.tools estimate low
---
## _REVOKE_SCRIPT_PED_REQUEST

```c
// 0xB715BE854CEFEE53
void _REVOKE_SCRIPT_PED_REQUEST(int p0);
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
 "estimate": "PED::_REVOKE_SCRIPT_PED_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scriptHash): FUN_141dc5300(DAT_14a9ec928, set 0, hash) removes a per-script key that 0x72B00F2F7F2ACB0B adds; 0x0A7E1E76CA3769B7 (just before it) does the same on set 1; what the set controls is unknown, no new evidence"
}
```
