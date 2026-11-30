---
ns: PED
aliases: ["_PED_LOAD_BEHAVIOUR_PROFILE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _PED_APPLY_SPEECH_GESTURES

```c
// 0x192B8E7233431AB2
void _PED_APPLY_SPEECH_GESTURES(Ped p0, Hash voiceHash);
```

## Parameters
* **p0**:
* **voiceHash**:

## Research
```json
{
 "rva": "0x04BD2D60",
 "calls": 175,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Writes into the gesture component shared with SET_PED_CAN_PLAY_GESTURE_ANIMS (flag +0x10|1, table lookup FUN_1431ad630) or queues command 0x20021. 175 calls, often with the same hash passed to SET_AMBIENT_VOICE_NAME. Sorts before _PED_APPLY_SPEECH_RELATIONSHIP. | third blind reading agrees: _PED_APPLY_SPEECH_PROFILE"
}
```
