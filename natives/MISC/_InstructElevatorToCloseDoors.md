---
ns: MISC
confidence: rage.tools estimate low
---
## _INSTRUCT_ELEVATOR_TO_CLOSE_DOORS

```c
// 0xE383B9CDB834430B
void _INSTRUCT_ELEVATOR_TO_CLOSE_DOORS(int p0, int p1, BOOL p2, float p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03C19C60",
 "calls": 319,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "MISC::_INSTRUCT_ELEVATOR_TO_CLOSE_DOORS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: unchanged: request type 1 through 142c11320 into the per-floor request list (+0x70/+0x78, entries {script, type, expiry, ?, bool}); nothing in the engine names the four types"
}
```
