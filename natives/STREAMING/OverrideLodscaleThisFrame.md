---
ns: STREAMING
confidence: rage.tools exe-ghidra-medium-official
---
## OVERRIDE_LODSCALE_THIS_FRAME

```c
// 0x903D65451CCA559A
void OVERRIDE_LODSCALE_THIS_FRAME(float scale);
```

## Parameters
* **scale**:

## Research
```json
{
 "rva": "0x04460A10",
 "calls": 34,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Stores the float at 14a15e204 and sets this-frame bit 2 in 14a15e238; scripts call it every frame with 1.0/0.5/0.7/2.05; matches GTA V OVERRIDE_LODSCALE_THIS_FRAME (void(float))",
 "estimate": "STREAMING::OVERRIDE_LODSCALE_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: GTA V name; (float): 143e57bb0 stores it at 14a15e204 and sets this-frame bit 2 in 14a15e238; values 1.0/0.5/0.7/2.05; the bracket is broken here (SET_NO_LOADING_SCREEN and LOAD_SCENE_* out of order), fits NEW_LOAD_SCENE_STOP..PED_HAS_USE_SCENARIO_TASK; LOD use not verified"
}
```
