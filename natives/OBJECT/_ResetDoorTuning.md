---
ns: OBJECT
confidence: rage.tools estimate low
---
## _RESET_DOOR_TUNING

```c
// 0xA2A64F95E82383DD
void _RESET_DOOR_TUNING(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD6170",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_RESET_DOOR_TUNING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: door id -> door component (FUN_142c13020) -> FUN_143ae25d0(+0x40, +0x50): takes a value from the +0x50 data (FUN_142c15f60 / FUN_141a78480) and applies it through FUN_14173ca00; called on single doors by hash; meaning not read; sorts after 0xCC07"
}
```
