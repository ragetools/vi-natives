---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_RESET_TIME_OF_COMPOUND

```c
// 0xBA22CF0CD6185A91
void _SET_RESET_TIME_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15E70",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_RESET_TIME_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, int) -> 142afb5f0 writes compound record +0x1c; getter 142afb610 is native 0x8B8A, whose caller clears the local flag (0xBC21 -> +0x78) and calls BA22(c,0) once the time <= _GET_SECONDS_SINCE_BASE_YEAR; scripts store now or now+N hours (0x78887E27) here and in 0x83CD (+0x18); the word RESET is a guess"
}
```
