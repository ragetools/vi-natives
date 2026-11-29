---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SET_SCRIPT_FLAGS

```c
// 0xF307B174AC56920D
void _TELEMETRY_SET_SCRIPT_FLAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CAF70",
 "calls": 183,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SET_SCRIPT_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> writes DAT_149e24d98+0x128+0x98 and re-evaluates four states; always called as F307(0x2538D1A96F333EA8() | 2); DAT_149e24d98 is also the dispatch target of E16D's message objects; subsystem still unidentified"
}
```
