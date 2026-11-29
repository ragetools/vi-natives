---
ns: PATH
confidence: rage.tools exe-behaviour-medium
---
## _STOP_ROUTE_IN_GPS_SLOT

```c
// 0xFD65655FBAC675BE
void _STOP_ROUTE_IN_GPS_SLOT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C17590",
 "calls": 224,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "142a78f50 on the GPS manager (140936f40 -> DAT_147bc7e88, shared with GET_GPS_BLIP_ROUTE_FOUND/LENGTH, which read slot 1 at stride 0x2fb90): clears slot arg (145840a50(slot,1)), toggles its bit in the active mask (+0xc), fires change callbacks (+0x230); 177 of 224 calls pass 1 (the blip-route slot), next to REMOVE_BLIP/DOES_BLIP_EXIST"
}
```
