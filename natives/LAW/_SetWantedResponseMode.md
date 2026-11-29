---
ns: LAW
confidence: rage.tools estimate low
---
## _SET_WANTED_RESPONSE_MODE

```c
// 0x701688175A848643
void _SET_WANTED_RESPONSE_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD8C60",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "LAW::_SET_WANTED_RESPONSE_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int 0..6): thunk 0x1436e3f70 stores it at 0x148efe7d8; read only by 0x1402eb950 inside 0x1402eb890, an entity test that uses the ped law component default slot +0xcc00 and returns true when the mode is not 0 or 6; scripts drive it from a state machine with values 1..6; meaning of the mode is a guess"
}
```
