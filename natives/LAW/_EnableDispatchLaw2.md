---
ns: LAW
confidence: rage.tools listing-guess
---
## _ENABLE_DISPATCH_LAW_2

```c
// 0xB59B3DEC8EFBB72B
void _ENABLE_DISPATCH_LAW_2(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E92890",
 "calls": 46,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "LAW::_SUPPRESS_LAW_RESPONSE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "sets bit 25 of the ped's law record +0x10 flags (same record as 0xD8FB); scripts toggle it on the player and companions next to 0x8E36(ped, law, 0) when a mission starts; sorts after the 0xD8FB/0x7B8D/0x6966 siblings in the run after SUPPRESS_CRIME_THIS_FRAME; noun guessed"
}
```
