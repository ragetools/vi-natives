---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_PAUSE_CONDITION_MET_FOR_SCRIPT

```c
// 0xEADD6B39D749F8B8
BOOL _IS_PAUSE_CONDITION_MET_FOR_SCRIPT(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A89190",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_PAUSE_CONDITION_MET_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (16-byte script id, int, &int reason) -> bool: GUID map DAT_14a922c08 (key 145258940) record +0x18 evaluated by 14040f6d0/145258af0 (a callback condition) with an out reason; the caller passes _GET_SCRIPT_THREAD_GUID(GET_ID_OF_THIS_THREAD), returns 400 when true, else branches on reason 6/7 (7 -> law search-area check 0x6F76); words guessed, IS_PA.. forced by the bracket"
}
```
