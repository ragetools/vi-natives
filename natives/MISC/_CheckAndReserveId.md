---
ns: MISC
confidence: rage.tools estimate low
---
## _CHECK_AND_RESERVE_ID

```c
// 0x7F5ACEFFA35F1771
int _CHECK_AND_RESERVE_ID();
```

## Return value

## Research
```json
{
 "rva": "0x03E82DA0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_CHECK_AND_RESERVE_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: 0x143eb8e00 -> 0x1433485e0 on singleton 0x14856e340 (0x1417f9690) returns a value from its table (0x145ec0b10); scripts call it when a stored id is 0 and store the result under key 0xD79087A1; placeholder that keeps CAPTURE_ < x < CHECK_C"
}
```
