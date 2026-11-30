---
ns: PAD
aliases: ["_ADD_GAMEPLAY_PRESET_REQUEST"]
confidence: rage.tools exe-ghidra-medium
---
## _ADD_CONTROL_REQUEST

```c
// 0xFCF521ABE199E7EF
int _ADD_CONTROL_REQUEST(Hash presetName, int type, int layer);
```

## Parameters
* **presetName**:
* **type**:
* **layer**:

## Return value

## Research
```json
{
 "rva": "0x04BC6130",
 "calls": 526,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "input registry lock 0x14ab77b98, FUN_1441ca020 adds a preset request (e.g. \"DisableVehicleExit\", type 2) and returns a handle that scripts store and later remove with 0xB02B860C01D73770 / test with _DOES_CONTROL_REQUEST_EXIST",
 "estimate": "PAD::_ADD_GAMEPLAY_PRESET_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int, layer) -> same FUN_1441ca020 path with the int as the layer type it must match (scripts pass 2), handle kept for 0xB02B860C01D73770; sorts after the THIS_FRAME twin by the underscore rule; words guessed"
}
```
