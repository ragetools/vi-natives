---
ns: VEHICLE
aliases: ["IS_MODEL_STREAMING"]
confidence: rage.tools estimate low
---
## _IS_MODEL_EXCEEDING_SECONDARY_SIZE_LIMIT

```c
// 0xCB82C893E35BE5B0
BOOL _IS_MODEL_EXCEEDING_SECONDARY_SIZE_LIMIT(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0445F950",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_MODEL_EXCEEDING_SECONDARY_SIZE_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(model)->bool: same bbox-extent test as 16B2 (142b23620) against the second limit pair 147bd5b20/147bd5b28; native.cs wraps it beside 0D47; nouns guessed"
}
```
