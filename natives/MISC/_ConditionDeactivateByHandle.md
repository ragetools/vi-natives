---
ns: MISC
confidence: rage.tools estimate low
---
## _CONDITION_DEACTIVATE_BY_HANDLE

```c
// 0xB82973D8CEC7B558
BOOL _CONDITION_DEACTIVATE_BY_HANDLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CCF640",
 "calls": 38,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_CONDITION_DEACTIVATE_BY_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle) -> bool: FUN_1416a77b0 validates the handle against slot table DAT_149df79f8 (12-byte entries, generation at +6) and FUN_1416a7860(entry, 1) releases it, the same release 0x622C (_CONDITION_DEACTIVATE) applies by hash; scripts pass the value they stored from 0xDB93 (_CONDITION_ACTIVATE), e.g. worldevents Global_20C; kept between those two names; the CONDITION noun is the e"
}
```
