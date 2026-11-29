---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ELEVATOR_START_FLOOR

```c
// 0x634D7D8354291CC0
void _SET_ELEVATOR_START_FLOOR(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C1A6C0",
 "calls": 44,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_ELEVATOR_START_FLOOR",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143c1cc40: same override record as 0xC40C: int field = arg, bytes 0..2 = 0; values -1 (clear), 0, 6; floor reading of the int is a guess"
}
```
