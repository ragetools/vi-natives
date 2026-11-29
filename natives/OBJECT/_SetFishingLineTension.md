---
ns: OBJECT
confidence: rage.tools estimate low
---
## _SET_FISHING_LINE_TENSION

```c
// 0x73406ED11F4030B6
void _SET_FISHING_LINE_TENSION(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8F5B0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_FISHING_LINE_TENSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (rod or ped, float) -> fishing-rod extension 0xF8C4FCF4: +0x98 = value; the fishing script passes a 0..100 percentage /100; before _SET_FISHING_ROD_FLAGS; quantity guessed"
}
```
