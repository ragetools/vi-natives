---
ns: GRAPHICS
aliases: ["_DISABLE_FAR_ARTIFICIAL_LIGHTS"]
confidence: rage.tools exe-behaviour+list-medium
---
## DISABLE_LODLIGHTS

```c
// 0x953D811632D7B1D0
void DISABLE_LODLIGHTS(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C07380",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "handler 143c350d0 XOR CL,1 then 1435d1f20 stores the byte in DAT_146b526ec (static init 1 at 145bbf22d); 14082c660 returns its AND with a render-pass test, used by the render unit at 1435cd..1435d2: enabled = !value, as the GTA V command's CLODLights::SetEnabled(!value); scripts reset it beside DISABLE_VEHICLE_DISTANTLIGHTS, DOWNWASH/IN_WATER_PTFX, REGION_VFX; sorts DISABLE_IN_WATER_PTFX < L < DIS"
}
```
