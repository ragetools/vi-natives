---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_EQUIPPED_OUTFIT_FOR_PED

```c
// 0xC876053467457493
int _GET_EQUIPPED_OUTFIT_FOR_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E855A0",
 "calls": 138,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(ped) -> uint: ped +0x9c -> appearance component (FUN_1450a16e0, component 7); if +0x154 is set, first layer of +0x158 (+0x3e0); returns its hash unless the layer type nibble is 3 (composite); scripts compare it with outfit hashes (0x64A56FFB, 0xAEA1125F) before requesting a change; after _GET_ENTITY_FROM_ITEM, before GET_FRAME_COUNT"
}
```
