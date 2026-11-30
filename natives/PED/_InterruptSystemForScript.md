---
ns: PED
confidence: rage.tools estimate low
---
## _INTERRUPT_SYSTEM_FOR_SCRIPT

```c
// 0x0B8F0D65765931F0
void _INTERRUPT_SYSTEM_FOR_SCRIPT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BCF210",
 "calls": 28,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_INTERRUPT_SYSTEM_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141dc53d0(DAT_14a9ec928, category 1, hash, {}, 0): adds (calling thread, hash) to category 1 of a 7-category hold table; scripts pass their own script hash when a flag is set; 0x72B00F2F7F2ACB0B is the category 0 twin"
}
```
