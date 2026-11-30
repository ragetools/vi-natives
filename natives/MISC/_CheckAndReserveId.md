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
 "estimate_evidence": "() -> int: looks up an entry in a hashed table of singleton 0x14856e340 and returns its +0x10 id; scripts call it when the stored id for key 0xD79087A1 is 0 and store the result"
}
```
