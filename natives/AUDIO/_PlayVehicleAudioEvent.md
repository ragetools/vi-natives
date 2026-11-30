---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _PLAY_VEHICLE_AUDIO_EVENT

```c
// 0x0E476E913B7E5DC2
void _PLAY_VEHICLE_AUDIO_EVENT(Vehicle p0, Hash eventName, int p2);
```

## Parameters
* **p0**:
* **eventName**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF7200",
 "calls": 6,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "1404f0ed0(vehicle, hash, int, 0) on the vehicle's audio data; scripts pass 0x11B84735 next to _PLAY_VEHICLE_HORN_PATTERN | blind second reading: _PLAY_VEHICLE_AUDIO_EVENT"
}
```
