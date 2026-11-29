---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_PERSIST

```c
// 0xA21A9B863500F9D0
void _SET_PERSCHAR_PERSIST(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDAEE0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_PERSIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar): same sub-object as 0x98EC; FUN_14284e970 writes obj+0x12=1 unconditionally then runs the obj+0x13 setter FUN_141a14d40; the forced twin of 0x98EC, called right after it; flag meaning unknown; sorts SET_PERSCHAR_OUTFIT < x < 0x15D5 (_SET_PERSCHAR_POSITION)"
}
```
