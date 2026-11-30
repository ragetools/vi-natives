---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## REMOVE_VEHICLE_STUCK_CHECK

```c
// 0x52D51748927C61DD
void REMOVE_VEHICLE_STUCK_CHECK(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8D210",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(veh): 141fbba70(veh,2) id, then 1429e28e0 frees every slot (14 slots, 0x40 apart from DAT_14a4a7ed0) holding it via 141b83490; next handler is REMOVE_VEHICLE_UPSIDEDOWN_CHECK (same slot pattern in GTA V); called near IS_VEHICLE_STUCK_TIMER_UP; sorts (0x4AF6,UPSIDEDOWN_CHECK)"
}
```
