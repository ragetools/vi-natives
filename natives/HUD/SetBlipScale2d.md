---
ns: HUD
confidence: rage.tools exe-ghidra-official
---
## SET_BLIP_SCALE_2D

```c
// 0xD46FFD61197283D9
BOOL SET_BLIP_SCALE_2D(int blip, float scaleX, float scaleY);
```

## Parameters
* **blip**:
* **scaleX**:
* **scaleY**:

## Return value

## Research
```json
{
 "rva": "0x044BCDD0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "blip by handle (resolver shared with SET_BLIP_SCALE), packs the two floats into a vector and calls the blip's vf+0x68; script: BLIP_ADD_FOR_COORDS then (blip,1.5,1.5); sits just before SET_BLIP_SCALE",
 "estimate": "HUD::SET_BLIP_SCALE_2D",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (blip, float x, float y) -> bool; 1444f7e00: object by handle (1415446d0), packs the two floats and calls its vf+0x68; script: BLIP_ADD_FOR_COORDS then (blip, 1.5f, 1.5f) then SET_BLIP_SPRITE; GTA V name, not taken, X_2D sorts just before SET_BLIP_SCALE (0x44bce30)"
}
```
