---
ns: AUDIO
confidence: rage.tools estimate low
---
## _TRIGGER_VEHICLE_ITEM_EVENT

```c
// 0x2A4BE507A09EF9BE
void _TRIGGER_VEHICLE_ITEM_EVENT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BFA310",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_TRIGGER_VEHICLE_ITEM_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash) -> 144bfb7c0: CVehicle (140d35050), its +0x9c component (1404cba40) must exist, then fills an event struct (14542ba00; kind 2, mode 2, the hash, the vehicle) and posts it with 140952e10 (shared poster, ~20 callers); the one call (shared) passes 0x64C39146 when an item hash is 0x2A1B3FE0; run TRIGGER_MUSIC_EVENT_WITH_HASH..UNFREEZE_RADIO_STATION with wave-3 BA3C _TRY"
}
```
