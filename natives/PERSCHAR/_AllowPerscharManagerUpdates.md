---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_MANAGER_UPDATES

```c
// 0xE0D39E36D16A8557
void _ALLOW_PERSCHAR_MANAGER_UPDATES();
```

## Research
```json
{
 "rva": "0x04BC6760",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_MANAGER_UPDATES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 145ebd4d0(0): clears byte +0x10 of the singleton DAT_14a9ec8e8; 0xF1F46645103A3998 sets it to 1 (thunk 144be67b0) at the start of the same bankheistfinale flow, this clears it in cleanup right after looping 0x22C4 over persistent characters; sorts between 0xC6A9 and 0x22C4 (both estimated ALLOW_PERSCHAR_); guessed"
}
```
