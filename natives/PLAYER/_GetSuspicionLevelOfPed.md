---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus
---
## _GET_SUSPICION_LEVEL_OF_PED

```c
// 0x54EB353FB695866D
float _GET_SUSPICION_LEVEL_OF_PED(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045020C0",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> float 0..1: resolves the ped, reads a per-ped value from the local player component +0x10e0 and remaps it piecewise (0.2/0.5/0.85 knees) to a meter, 1.0 at max; heist scripts act when it reaches 1.0. | blind second reading: _GET_SUSPICION_LEVEL_FOR_PED"
}
```
