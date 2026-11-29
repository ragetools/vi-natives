---
ns: PAD
confidence: rage.tools estimate low
---
## _ADD_GAMEPLAY_PRESET_REQUEST_THIS_FRAME

```c
// 0x57C08508BA6108A5
int _ADD_GAMEPLAY_PRESET_REQUEST_THIS_FRAME(unsigned int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BC60C0",
 "calls": 2317,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PAD::_ADD_GAMEPLAY_PRESET_REQUEST_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, 2-byte layer from 0xBB1B5FAE4489DB07) -> FUN_1419cfa60(out,1,hash,0,layer) -> FUN_1441ca020: preset entry (0x98 bytes, DAT_14ab7a0a8) whose u16 arrays are input-action lists, layer type must equal 1; result usually dropped, called per frame (\"DisableVehicleExit\"); first handler of the sorted run (sorts before 0xFCF5 and ADD_NAVMESH_BLOCKING_OBJECT); run holds PAD natives so "
}
```
