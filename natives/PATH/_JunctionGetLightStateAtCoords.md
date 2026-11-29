---
ns: PATH
confidence: rage.tools estimate low
---
## _JUNCTION_GET_LIGHT_STATE_AT_COORDS

```c
// 0x1BB5DAAD21AA23D1
int _JUNCTION_GET_LIGHT_STATE_AT_COORDS(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04469AF0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PATH::_JUNCTION_GET_LIGHT_STATE_AT_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (coords) -> int; 14446c6f0: 144ed8850(coords, 2500.0, 0), the same junction search the junction-id native uses, returns junction +0x754; backseatholdup extends a timer when > 0; the field meaning is a guess"
}
```
