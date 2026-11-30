---
ns: STREAMING
aliases: ["_SET_WEATHER_SAMPLE_COORDS"]
confidence: rage.tools estimate low
---
## _SETUP_STREAMING_FOCUS

```c
// 0xF1D3C794F879B039
void _SETUP_STREAMING_FOCUS(Vector3 p0, int p1);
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
 "estimate": "STREAMING::_SETUP_STREAMING_FOCUS",
 "estimate_confidence": "low",
 "estimate_evidence": "Appends (coords, int) to a fixed-size global array of 0x20-byte entries; shared.cs passes GET_FINAL_RENDERED_CAM_COORD() and points offset from it, always -1. Consumer not read."
}
```
