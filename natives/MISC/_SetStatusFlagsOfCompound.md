---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_STATUS_FLAGS_OF_COMPOUND

```c
// 0xA88D9297C4D9358E
void _SET_STATUS_FLAGS_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C163E0",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_STATUS_FLAGS_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, mask) -> 142afaf00 ORs the mask into compound record +0x30 and, when it changed, posts an event (145cc9da0) to manager DAT_14ab7f658; the clear twin 0xED8DCFCD7DCDCE0C (3c066a0, 142afaf60, ANDN) sorts under C; +0x30 is also returned by 0xF775 (first pass _GET_PROPERTY_DATA_OF_TERRITORY); distinct from the state flags at +4 (_SET_STATE_FLAG_OF_COMPOUND)"
}
```
