---
ns: MISC
confidence: rage.tools estimate low
---
## _TERMINATE_LOCATION_REQUEST

```c
// 0xF4BD6D25E52E1D3E
BOOL _TERMINATE_LOCATION_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD9660",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_TERMINATE_LOCATION_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int id) -> bool: checks the id belongs to the current thread (FUN_143cdbcd0, TLS thread +0x348) then FUN_142f6c9a0 removes it from map DAT_149e25488/490, the map that REQUEST handler 0x79066333149CF13C (0x3cd5f60, core FUN_143cdf0f0 over location hashes via 142f04fe0) fills; scripts call it then clear their held flag; verb chosen to sort after SUBTRACT_"
}
```
