---
ns: MAP
confidence: rage.tools exe-behaviour-medium
---
## _SET_MINIMAP_FOW_REVEAL_SCRIPT_AREA

```c
// 0xD914996C71387FF6
void _SET_MINIMAP_FOW_REVEAL_SCRIPT_AREA(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C2720",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(script area, fow layer hash) -> FUN_1444ef3c0: FUN_144f1f810 resolves the script area, and its name hash +0x10 and the layer hash go to FUN_142a76c50 on map manager FUN_1417133c0 (+0x120 hash table of layers, vfunc +0x58 collects cells); scripts call it right after _SET_MINIMAP_FOW_SHOULD_UPDATE(1, 0x36548962) with the same layer; sorts after SET_MINIMAP_FOW_REVEAL_COORDINATE (the run is not orde"
}
```
