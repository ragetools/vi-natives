---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _TRIGGER_PERSCHAR_STATE

```c
// 0xB21EAEECFFE1B337
void _TRIGGER_PERSCHAR_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92970",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_TRIGGER_PERSCHAR_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary-searches the perschar table 0x1478ABA10 by hash, and only when the new level exceeds the stored one writes it (+0xD) with a timestamp and marks the perschar dirty (RESET_PERSCHAR_DIRT callee); scripts pass player_lucia with 0/2/3/4 by hit severity."
}
```
