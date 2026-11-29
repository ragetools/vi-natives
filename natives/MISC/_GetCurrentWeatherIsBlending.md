---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_WEATHER_IS_BLENDING

```c
// 0x40221393C9671267
BOOL _GET_CURRENT_WEATHER_IS_BLENDING();
```

## Return value

## Research
```json
{
 "rva": "0x03E85030",
 "calls": 18,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_WEATHER_IS_BLENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 0 args -> bool; callee 145dc39c0 unreadable (Ghidra I/O error, retried); call sites gate SET_WEATHER_TYPE and timecycle changes on it; model estimate kept because it sorts in the bracket"
}
```
