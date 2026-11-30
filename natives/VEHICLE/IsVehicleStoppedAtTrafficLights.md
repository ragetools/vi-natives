---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## IS_VEHICLE_STOPPED_AT_TRAFFIC_LIGHTS

```c
// 0xA6F8F9EADD35F464
BOOL IS_VEHICLE_STOPPED_AT_TRAFFIC_LIGHTS(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8A900",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(veh)->bool: 144eb35a0(type byte +0x30, ecs id) driving record +0x198 == 2; the only list name strictly between IS_VEHICLE_STOLEN and IS_VEHICLE_STOPPED; called next to IS_VEHICLE_STOPPED and GET_ENTITY_SPEED",
 "scripthook_vi_guess": "IS_VEHICLE_STOPPED_AT_TRAFFIC_LIGHTS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
