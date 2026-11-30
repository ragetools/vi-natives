---
ns: PLAYER
aliases: ["_SET_INTERACTION_PROGRESS"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_PLAYER_ACTION_PROMPT_PROGRESS

```c
// 0x45D685814FA02FEC
void _SET_PLAYER_ACTION_PROMPT_PROGRESS(int action, float progress);
```

## Parameters
* **action**:
* **progress**:

## Research
```json
{
 "rva": "0x045079B0",
 "calls": 109,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_144511120 writes float +0x930 of the class-0xD5CBB7E8 action only while its state +0x1e0 is active; scripts feed 0..1 accumulators (0.99, lerp, frame-time sums): a progress fill",
 "estimate": "PLAYER::_SET_INTERACTION_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, float) FUN_144511120 writes +0x930 of the class-0xD5CBB7E8 object only while its state +0x1E0 is in one of two states; scripts feed accumulators of GET_FRAME_TIME/GET_CONTROL_NORMAL toward 1.0; noun aligned with the shipped INTERACTION family"
}
```
