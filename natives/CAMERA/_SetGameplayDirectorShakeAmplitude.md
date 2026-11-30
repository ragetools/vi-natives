---
ns: CAMERA
aliases: ["_SET_GAMEPLAY_CAM_SHAKE_NAMED_AMPLITUDE"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_GAMEPLAY_DIRECTOR_SHAKE_AMPLITUDE

```c
// 0x7020758A01022391
void _SET_GAMEPLAY_DIRECTOR_SHAKE_AMPLITUDE(int shakeHash, float amplitude);
```

## Parameters
* **shakeHash**:
* **amplitude**:

## Research
```json
{
 "rva": "0x03CD7550",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "finds the named shake in the gameplay director's shake map (+0x244/+0x248, else list +0x230), stores the amplitude at +0x38 and stops it when negative; shares code with SET_GAMEPLAY_CAM_SHAKE_AMPLITUDE; scripts pass a shake hash and 0 before SHAKE_GAMEPLAY_CAM.",
 "estimate": "CAMERA::_SET_GAMEPLAY_CAM_SHAKE_NAMED_AMPLITUDE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order: (int shake hash, float): 0x143cdda90 -> 0x144166d00(gameplay director 0x145073c10, hash, amp) finds the shake in the director map +0x244/+0x248 (else list +0x230), stores amp at +0x38 and stops it (0x144a1dd10) when amp <= 0; the same map SET_GAMEPLAY_CAM_SHAKE_AMPLITUDE (0x3cd74b0, helper 0x144166cd0) writes; scripts pass -1.0/0 next to STOP_GAMEPLAY_CAM_SHAKING/SHAKE_GAMEPLAY_CAM; NAMED k"
}
```
