---
ns: MISC
confidence: rage.tools estimate low
---
## _CONFIRM_COMPOUND_ITEM

```c
// 0x468C4356AD8674E6
void _CONFIRM_COMPOUND_ITEM(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C06830",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CONFIRM_COMPOUND_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "142afa460 compound counter pair; when changed, latches it and if item record (142afa550) +0x10 <= counter posts event type 4 (14270b370) for compound/item; called after 0x1D7FBA4C5BE761AA(...,1)"
}
```
