---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_PED_SPEAKING_DISABLED

```c
// 0xD7F9C3F341479E19
BOOL _IS_PED_SPEAKING_DISABLED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4420",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_PED_SPEAKING_DISABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: same byte +0x4A, bit 0x2 (true without a component), beside pain (0x4) and ambient speech (0x8) disabled; scripts skip conversation logic when true; which setter writes it is unread"
}
```
