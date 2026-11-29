---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_COMPOUND_EVENT_TIMES

```c
// 0xD0D6F56EB6EA0DB8
void _CLEAR_COMPOUND_EVENT_TIMES(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C060B0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_COMPOUND_EVENT_TIMES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, key hash) -> thunk 142afb4f0 removes every 16-byte record (compound, key, sub, time) of the global list DAT_147bd1c60/1c5c that wave-3 _READ_TERRITORY_EVENT_TIME (E96C) searches and 8BB3 writes; scripts pass key 0x306413E1 with \"checkpoints\"/\"robbery\" sub-keys"
}
```
