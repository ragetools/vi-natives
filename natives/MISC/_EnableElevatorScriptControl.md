---
ns: MISC
confidence: rage.tools estimate low
---
## _ENABLE_ELEVATOR_SCRIPT_CONTROL

```c
// 0xBB645630B481D399
void _ENABLE_ELEVATOR_SCRIPT_CONTROL(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C18D10",
 "calls": 442,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_ENABLE_ELEVATOR_SCRIPT_CONTROL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: writes the per-elevator override record (hash -> {byte, byte, int}) in DAT_149eddd68/70 via 142c11970; what the record switches is not read"
}
```
