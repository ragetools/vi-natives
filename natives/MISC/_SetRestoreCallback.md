---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_RESTORE_CALLBACK

```c
// 0x0A448C7BE12A8065
void _SET_RESTORE_CALLBACK(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E914E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_RESTORE_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Delegate or 0) -> void: marks the script-heap object live (DAT_14abce178 range, DAT_14abce1f8) and 145c20b00 / 141e0fd40 store it for the current script under lock 0x14abc3b80; scripts pass a delegate, or 0 at cleanup; which event calls it is unread"
}
```
