---
ns: AUDIO
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_AUDIO_CLEAR_COUNTER

```c
// 0x29BCE81127E769D6
void _FREEZE_VEHICLE_AUDIO_CLEAR_COUNTER(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2C00",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_FREEZE_VEHICLE_AUDIO_CLEAR_COUNTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle): component via FUN_1400f7490(+0x9C) record at +0xF38: sets dword +8 to 0 and frees the record (FUN_144119af0) when words +0,+4,+8,+0xC are all zero; called after unlocking the vehicle doors; twin of F71B; bracket FREEZE_MICROPHONE < x < _GET_SCRIPTED_CONVERSATION_TIME_REMAINING"
}
```
