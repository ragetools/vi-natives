---
ns: PLAYER
confidence: rage.tools estimate low
---
## _LOCK_PROTAGONIST_SWITCH

```c
// 0x792FBBF0DA35D0F9
void _LOCK_PROTAGONIST_SWITCH();
```

## Research
```json
{
 "rva": "0x04503E60",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_LOCK_PROTAGONIST_SWITCH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> void: FUN_144515230 sets player manager byte +0x191 once (the byte 0x7FDE reads) and posts event 0x83E5B5BF through DAT_14ab7f658; scripts call it right after 0x5D46 (which latches +0x190) at story end points; latch meaning guessed"
}
```
