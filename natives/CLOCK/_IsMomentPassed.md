---
ns: CLOCK
confidence: rage.tools estimate low
---
## _IS_MOMENT_PASSED

```c
// 0xC2141194B0CD85A4
BOOL _IS_MOMENT_PASSED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4500",
 "calls": 27,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "CLOCK::_IS_MOMENT_PASSED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: arg < FUN_140762fd0() = FUN_145351dc0(clock DAT_14ab5cdc0, 1970): days*86400 + time of day, the game clock in seconds since the base year; scripts gate clock work on it; word forced: after _IS_LOCKED_DOOR (0x3cd44a0) and before the two location tests at 0x3cd4560/45c0"
}
```
