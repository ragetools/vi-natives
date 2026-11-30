---
ns: PLAYER
confidence: rage.tools estimate low
---
## _PERMANENTLY_DISABLE_PROTAGONIST_MODE

```c
// 0x5D4685E6C5EFEE4F
void _PERMANENTLY_DISABLE_PROTAGONIST_MODE();
```

## Research
```json
{
 "rva": "0x04504390",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_PERMANENTLY_DISABLE_PROTAGONIST_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets player manager byte +0x190 once, zeroes +0x17c, +0x184 and +0x194 and posts event 0x9DF7C658/0x281B49C9; scripts call it just before 0x792F at confrontation ends."
}
```
