---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_MAP_POI_VISIT_TRACKING

```c
// 0xCB698BE5499AABE9
void _SET_MAP_POI_VISIT_TRACKING(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E90B20",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MAP::_SET_MAP_POI_VISIT_TRACKING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool) -> void: 142b0ea40 stores 0x1498f8088; when false it frees the visited set 0x1498f8090 (0x10-byte nodes) and walks the 0x90-byte groups at 0x1498f8148 calling 1401f13d0; gamemodes sets 1 and clears 0 around a task; same POI manager as 0xDB55"
}
```
