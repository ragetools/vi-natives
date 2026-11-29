---
ns: STREAMING
confidence: rage.tools estimate low
---
## _PREFETCH_SWITCH_DESTINATION

```c
// 0xF9E86A6458EF1A4B
void _PREFETCH_SWITCH_DESTINATION(Vector3 p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04460B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_PREFETCH_SWITCH_DESTINATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vector): only while no player switch runs (1451ed070 false, state 0x1476d4a40) calls 14265d0b0(pos), a function of the player switch manager (14265xxxx); gamemodes.story000 calls it throttled by game time; bracket PED_HAS_USE_SCENARIO_TASK..REMOVE_ (PRE fits); 14265d0b0 not readable (Ghidra I/O errors)"
}
```
