---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_TRANSIENT_GLOBAL_FLAG

```c
// 0xB99A6A1A02BBBC84
void _SET_TRANSIENT_GLOBAL_FLAG(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508E60",
 "calls": 64,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_TRANSIENT_GLOBAL_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> FUN_14450fa60: writes the global byte DAT_146d318b0, read only by FUN_1401a8c60 (bit 0); called 1 then 0 around club and party scenes with music events; no consumer identified, the name only states the write"
}
```
