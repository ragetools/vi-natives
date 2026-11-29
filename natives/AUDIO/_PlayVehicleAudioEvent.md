---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PLAY_VEHICLE_AUDIO_EVENT

```c
// 0x0E476E913B7E5DC2
void _PLAY_VEHICLE_AUDIO_EVENT(Entity p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF7200",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "AUDIO::_PLAY_VEHICLE_AUDIO_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, hash, int) -> 1404f0ed0(veh, hash, int, 0) on the vehicle's +0x9c audio data (needs a positive value from 1404f1200); scripts pass hashes 0x11B84735/0x1D3F8F70 (next to _TRIGGER_SONAR_BLIP_ON_ENTITY); sorts _PLAY_SOUND_FROM_SCRIPTED_PED_AMBIENT_SPEECH < x < _PRELOAD_SCRIPTED_CONVERSATION"
}
```
