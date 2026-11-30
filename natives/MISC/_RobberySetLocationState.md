---
ns: MISC
aliases: ["_SCENARIO_LOCATION_SET_FLAGS"]
confidence: rage.tools estimate low
---
## _ROBBERY_SET_LOCATION_STATE

```c
// 0x9A32FF9998EAE7BC
void _ROBBERY_SET_LOCATION_STATE(Hash p0, int p1, int p2, int p3, int p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04461440",
 "calls": 17,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "MISC::_ROBBERY_SET_LOCATION_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks a location hash up in table 149e25070, needs state 3, sets properties 0x13/9/10/11 and recomputes property 7 from a bank module (0x3A15DB98); robberbankjob and motelmontage pass store location hashes (convenience_tw*) with (1,0,0,0,0)"
}
```
