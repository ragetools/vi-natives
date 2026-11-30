---
ns: HUD
confidence: rage.tools listing-guess
---
## _UI_PROMPT_CLEAR_HORIZONTAL_ORIENTATION

```c
// 0xBEBD6CD59F6ACA73
void _UI_PROMPT_CLEAR_HORIZONTAL_ORIENTATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FBB20",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_UI_PROMPT_UNREGISTER_HORIZONTAL_ORIENTATION",
 "estimate_confidence": "low",
 "estimate_evidence": "removes the entry whose id equals the handle from the list the horizontal-orientation register fills (manager +0x20/+0x28) and marks it dirty; called once on cleanup; CLEAR would sort before REGISTER_BEGIN just ahead of it, so verb changed"
}
```
