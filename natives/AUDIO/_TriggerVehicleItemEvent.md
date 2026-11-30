---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus-3
---
## _TRIGGER_VEHICLE_ITEM_EVENT

```c
// 0x2A4BE507A09EF9BE
void _TRIGGER_VEHICLE_ITEM_EVENT(Vehicle p0, Hash eventHash);
```

## Parameters
* **p0**:
* **eventHash**:

## Research
```json
{
 "rva": "0x04BFA310",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, hash): requires the vehicle's audio entity (1458d9930 via the SET_HORN_ENABLED resolver), fills an event struct (14542ba00; kind 2, mode 2, the hash, the vehicle) and posts it (140952e10); one shared.cs call; event meaning guessed | third blind reading agrees: _TRIGGER_VEHICLE_AUDIO_EVENT"
}
```
