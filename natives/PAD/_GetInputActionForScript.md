---
ns: PAD
confidence: rage.tools exe-ghidra-medium
---
## _GET_INPUT_ACTION_FOR_SCRIPT

```c
// 0xA1607A446D5B2865
Any _GET_INPUT_ACTION_FOR_SCRIPT(Hash action);
```

## Parameters
* **action**:

## Return value

## Research
```json
{
 "rva": "0x04BCB110",
 "calls": 230,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "finds the calling script's record (thread +0x348) in DAT_147453c00 and returns the input action object for the hash; scripts pass INPUT_FRONTEND_PAUSE etc. and bind callbacks via IInputAction.Method_12",
 "estimate": "PAD::_GET_INPUT_ACTION_FOR_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (action hash: literals \"INPUT_CONTEXT_RT\", \"INPUT_SCRIPT_LT\", \"INPUT_AIM\") finds the calling script's record (thread +0x348) in DAT_147453c00 and returns a 64-bit handle scripts test as pressed; sorts before the shipped _GET_IS_PED_IN_DISPUTE_WITH_PED, consistent with GET_IN..; INPUT is from the literals, the rest guessed"
}
```
