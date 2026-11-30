---
ns: VEHICLE
aliases: ["_AUDIO_GET_ID_FROM_INDEX"]
confidence: rage.tools estimate low
---
## _BAKE_VEHICLE_SETUP_FROM_STORED_STATE

```c
// 0xECAB6CD21D966CC2
Hash _BAKE_VEHICLE_SETUP_FROM_STORED_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7F180",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_BAKE_VEHICLE_SETUP_FROM_STORED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(id) -> hash: 1424ef650 finds the stored vehicle-state record (list 14a4b9c30 written by 0xB06B/0x7C4A) and 1432e8450 builds a setup instance from it; scripts read the id saved from 0x7C4A, default 0x1B29D736 when 0, then 0x6641(veh, hash)"
}
```
