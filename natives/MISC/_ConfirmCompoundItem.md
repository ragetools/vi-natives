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
 "estimate_evidence": "confidence:low: (compound hash, item hash) -> 142afbd70: compound item record (142afa550, 0x24-byte items at +0xb0/+0xb8); when the global counter passes the item's +0x10 it posts event type 4 (14270b370) to DAT_14ab7f658. Called after 0x5817 add / 0x1D7F set in case 4 of a compound state machine"
}
```
