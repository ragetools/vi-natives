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
 "estimate_evidence": "Sets player manager byte +0x191 once and posts event 0x83E5B5BF with the mode FUN_14284a8f0 derives from +0x190/+0x191; scripts call it right after 0x5D46 (which sets +0x190)."
}
```
