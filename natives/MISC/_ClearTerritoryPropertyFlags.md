---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_TERRITORY_PROPERTY_FLAGS

```c
// 0xED8DCFCD7DCDCE0C
void _CLEAR_TERRITORY_PROPERTY_FLAGS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C066A0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_TERRITORY_PROPERTY_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, mask) -> thunk 142afaf60: clears mask bits of record +0x30 (setter 142afaf00 ORs them; _GET_PROPERTY_DATA_OF_TERRITORY reads +0x30) and posts event type 1 (145cc9da0) when it changed; compound* programs; same event as C907"
}
```
