---
ns: SCRIPT
aliases: ["_UI_PROMPT_RESET_FILTERS"]
confidence: rage.tools estimate low
---
## _RESET_SAVE_DATA_REGISTRATIONS

```c
// 0x85A10BF3EBDBDE7A
void _RESET_SAVE_DATA_REGISTRATIONS();
```

## Research
```json
{
 "rva": "0x0450B6D0",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_RESET_SAVE_DATA_REGISTRATIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 14582e9d0: clears every registry of list 147bc4780 and frees the loaded-callback list 147bc4788/4790 (non-0x10 categories); shared calls it under a tunable and before 0x2770"
}
```
