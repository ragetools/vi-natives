---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_WEATHER_SAMPLE_COORDS

```c
// 0xF1D3C794F879B039
void _SET_WEATHER_SAMPLE_COORDS(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A953E0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_WEATHER_SAMPLE_COORDS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vector3, int -1) -> 144a9b1b0 -> 1427601d0(vec, int); shared.cs passes GET_FINAL_RENDERED_CAM_COORD() and points offset from it, always -1; callee not read; bracket after 0xF6BA, before 0x8FB5"
}
```
