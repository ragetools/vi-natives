---
ns: HUD
aliases: ["_SET_DISPLAY_CONTEXT_PRIORITY"]
confidence: rage.tools estimate low
---
## _SET_CUSTOM_MESSAGE_STYLE

```c
// 0x9477CE7F7543E254
void _SET_CUSTOM_MESSAGE_STYLE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C2C50",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_CUSTOM_MESSAGE_STYLE",
 "estimate_confidence": "low",
 "estimate_evidence": "Calls vfunc +0x70 of the UI object at 149e24da0 (beside the data-binding registry) with the int; one shared.cs call right before posting a UI message struct with a duration; meaning a guess"
}
```
