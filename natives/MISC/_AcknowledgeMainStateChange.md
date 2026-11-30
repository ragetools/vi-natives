---
ns: MISC
aliases: ["_ACKNOWLEDGE_STATE_CHANGE"]
confidence: rage.tools estimate low
---
## _ACKNOWLEDGE_MAIN_STATE_CHANGE

```c
// 0x4D57816AC4DF0CF7
void _ACKNOWLEDGE_MAIN_STATE_CHANGE();
```

## Research
```json
{
 "rva": "0x044FBA00",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_ACKNOWLEDGE_MAIN_STATE_CHANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14588cf90 clears global 0x149df77c8 and sets byte +0x38 of singleton 0x147bc4720 (the same write 0x503A does to every child); one call in shared.cs after list processing; system unidentified."
}
```
