---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _GENERATE_SCRIPT_EVENT

```c
// 0x17B3E5EBDB922FB6
void _GENERATE_SCRIPT_EVENT(int p0, Any p1, Entity p2, Any p3, int p4, Any* p5, int p6, BOOL p7, BOOL p8, Entity p9, int p10);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
* **p10**:

## Research
```json
{
 "rva": "0x044BE350",
 "calls": 9,
 "arg_cells": 13,
 "return_cells": 0,
 "estimate": "SCRIPT::_GENERATE_SCRIPT_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 13 cells: (event hash, int, 2-cell thread Guid, int, int, uint array, int, bool, int, 2-cell Guid, int); 1444f6650 jumps straight to the script event sender 141ab0880 that 0xB9045DB19E7155F4 wraps; 9 calls with event hashes (0xAE6E9C22, ...); GENERATE sorts before GET_ACTIVE_VEHICLE_MISSION_TYPE"
}
```
