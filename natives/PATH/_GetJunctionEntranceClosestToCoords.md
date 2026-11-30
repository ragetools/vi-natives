---
ns: PATH
aliases: ["_GET_INDEX_OF_NEAREST_ROUTE_NODE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_JUNCTION_ENTRANCE_CLOSEST_TO_COORDS

```c
// 0x9504A68AF6E55DAB
int _GET_JUNCTION_ENTRANCE_CLOSEST_TO_COORDS(int junction, Vector3 coords);
```

## Parameters
* **junction**:
* **coords**:

## Return value

## Research
```json
{
 "rva": "0x0445E1C0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(junction id, vec) -> int: resolves the junction with the resolver _JUNCTION_GET_ENTRANCE_INFO uses, 1435f1cb0 returns the entrance nearest the coords (<30m) or -1; nieemergent passes the result to _JUNCTION_GET_ENTRANCE_INFO",
 "estimate": "PATH::_GET_INDEX_OF_NEAREST_ROUTE_NODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (route id, vec) -> int: 144f4a800 resolves the record and 1435f1cb0 picks its node nearest the coord (the helper C8F7 _ENSURE_ROUTE_TO_COORD uses), -1 if none; scripts take the id from 59B3 and feed the index to 0xC20997AF2658F6AD; 'route' noun from the family"
}
```
