---
ns: MISC
aliases: ["_SET_TOP_PRIORITY_COMPOUND_STATE"]
confidence: rage.tools estimate low
---
## _SET_TOWN_PHASE_OF_COMPOUND

```c
// 0x77949F0967B23000
void _SET_TOWN_PHASE_OF_COMPOUND(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C16620",
 "calls": 123,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_TOWN_PHASE_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "143c23650: looks up state hash in compound's state list, refuses if current state (+0x58) has higher priority byte, else stores it and posts a compound event; 123 sites pair it with _SET_STATE_FLAG_OF_COMPOUND(c,2,1,0); noun TOWN chosen to sort after _SET_TOTAL_OF_TERRITORY_STAT"
}
```
