---
ns: HUD
confidence: rage.tools exe-ghidra-medium
---
## _IS_UI_MESSAGE_QUEUE_EMPTY

```c
// 0x3F6D1CC3BE72B720
BOOL _IS_UI_MESSAGE_QUEUE_EMPTY();
```

## Return value

## Research
```json
{
 "rva": "0x044C0B60",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "FUN_14183fab0: UI message manager (shared with _REGISTER_UI_MESSAGE_CALLBACK) +0x1458 count < 1; story sets a flag when false and waits until true before moving on",
 "estimate": "HUD::_IS_UI_MESSAGE_QUEUE_EMPTY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_14183fab0: UI message manager FUN_141390610 +0x1458 <= 0; story sets a flag when false and waits until it is true before moving on; the manager is the one the UI message posts (FUN_141ca1cd0) use"
}
```
