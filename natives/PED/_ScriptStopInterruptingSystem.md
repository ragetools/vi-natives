---
ns: PED
confidence: rage.tools estimate low
---
## _SCRIPT_STOP_INTERRUPTING_SYSTEM

```c
// 0x0A7E1E76CA3769B7
void _SCRIPT_STOP_INTERRUPTING_SYSTEM(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD5750",
 "calls": 54,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_SCRIPT_STOP_INTERRUPTING_SYSTEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_144be3e30 -> FUN_141dc5300(DAT_14a9ec928, category 1, key): removes what 0x0B8F0D65765931F0 added; 0xB715BE854CEFEE53 beside it does the same for category 0 (the pair of 0x72B00F2F7F2ACB0B); scripts pair them at cleanup with the same hash"
}
```
