---
ns: SCRIPT
aliases: ["_UI_PROMPT_RESET_CACHE"]
confidence: rage.tools estimate low
---
## _RESET_GLOBAL_SAVE_DATA_REGISTRATIONS

```c
// 0x27700F1680C9B2A3
void _RESET_GLOBAL_SAVE_DATA_REGISTRATIONS();
```

## Research
```json
{
 "rva": "0x0450B690",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "SCRIPT::_RESET_GLOBAL_SAVE_DATA_REGISTRATIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> 145b4afb0: clears registry set 147bc4720 (141adbc10) and frees the 12-byte loaded-callback list 147bc4798/47a0 that category 0x10 registrations fill; shared calls it with 0x85A1 when tearing down save handling"
}
```
