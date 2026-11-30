---
ns: OBJECT
aliases: ["_SET_FISHING_LINE_TENSION"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_FISHING_ROD_LINE_TENSION

```c
// 0x73406ED11F4030B6
void _SET_FISHING_ROD_LINE_TENSION(Entity p0, float tension);
```

## Parameters
* **p0**:
* **tension**:

## Research
```json
{
 "rva": "0x04A8F5B0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(rod object or ped, float): fishing-rod extension 0xF8C4FCF4 +0x98 = value; the fishing script raises a 0..100 value by 2 / lowers by 3 each tick and passes value/100.",
 "estimate": "OBJECT::_SET_FISHING_LINE_TENSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (rod or ped, float) -> fishing-rod extension 0xF8C4FCF4: +0x98 = value; the fishing script passes a 0..100 percentage /100; before _SET_FISHING_ROD_FLAGS; quantity guessed"
}
```
