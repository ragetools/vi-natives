---
ns: PAD
confidence: rage.tools estimate low
---
## _ADD_GAMEPLAY_PRESET_REQUEST

```c
// 0xFCF521ABE199E7EF
int _ADD_GAMEPLAY_PRESET_REQUEST(unsigned int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04BC6130",
 "calls": 526,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PAD::_ADD_GAMEPLAY_PRESET_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int, layer) -> same FUN_1441ca020 path with the int as the layer type it must match (scripts pass 2), handle kept for 0xB02B860C01D73770; sorts after the THIS_FRAME twin by the underscore rule; words guessed"
}
```
