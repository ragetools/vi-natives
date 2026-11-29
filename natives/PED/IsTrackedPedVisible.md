---
ns: PED
aliases: ["_IS_TRACKED_ENTITY_VISIBLE"]
confidence: rage.tools exe-behaviour+list
---
## IS_TRACKED_PED_VISIBLE

```c
// 0xD043456D3733248E
BOOL IS_TRACKED_PED_VISIBLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0F330",
 "calls": 381,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "entity (16-byte handle) -> 1407ba630, component 144edc640(+0x9c) -> 14067cd10(comp, 0x3dcccccd = 0.1f, 0,0,0), else the per-type visible bit DAT_14ab75fb0 -> bool; neighbour IS_TRACKED_PED_VISIBILITY_PERCENTAGE_NOT_LESS_THAN (0xDD4B, 143c2b4e0) runs the same resolver, component and 14067cd10 with percent*0.01, so this is the fixed-threshold tracked-visibility test the GTA V command is (IsPedVisibl"
}
```
