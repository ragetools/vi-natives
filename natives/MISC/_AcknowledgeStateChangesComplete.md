---
ns: MISC
confidence: rage.tools estimate low
---
## _ACKNOWLEDGE_STATE_CHANGES_COMPLETE

```c
// 0x29C54BAFD6B2D9CC
BOOL _ACKNOWLEDGE_STATE_CHANGES_COMPLETE();
```

## Return value

## Research
```json
{
 "rva": "0x044FBA80",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_ACKNOWLEDGE_STATE_CHANGES_COMPLETE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: FUN_14136bbf0 returns true only when every child in 0x147bc4780 has bit 0 of +0x38 set (the flag 0x503A sets); a script ORs 256 into a not-ready mask when it is false; system unidentified"
}
```
