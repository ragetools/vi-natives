---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _PUT_PERSCHAR_SLOT

```c
// 0x0FE70805F79483CA
BOOL _PUT_PERSCHAR_SLOT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8ED30",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PERSCHAR::_PUT_PERSCHAR_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (perschar hash, value != 0, slot <= 0x16) -> bool on the 0x948-byte record of DAT_1478aba10 (1427cb3e0), the slots 0xD6D2 swaps; verb invented to sort between POPULATE_NOW and _REGISTER_SCRIPT_TIMER"
}
```
