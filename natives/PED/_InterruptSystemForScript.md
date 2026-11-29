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
 "estimate_evidence": "confidence:low: FUN_144be85b0 -> FUN_141dc53d0(DAT_14a9ec928, category 1, key, {}, 0): adds (script thread, key hash) to category 1 of a 7-category hold table whose callbacks (table set by 145ba94b0) call FUN_1459eb480 when a category goes from empty to held; 0x0A7E1E76CA3769B7 removes it (FUN_141dc5300, cat 1); keys are script-name hashes; what the category inhibits is not identified"
}
```
