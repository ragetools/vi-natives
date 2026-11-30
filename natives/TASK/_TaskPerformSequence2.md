---
ns: TASK
confidence: rage.tools listing-guess
---
## _TASK_PERFORM_SEQUENCE_2

```c
// 0x6291CF62B03F5079
void _TASK_PERFORM_SEQUENCE_2(Entity p0, int p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C7730",
 "calls": 91,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "TASK::_TASK_PERFORM_SEQUENCE_DELAYED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped, sequence, float, float) -> sequence task built as TASK_PERFORM_SEQUENCE does (task 0x8d) with the two floats passed as the give-task options other tasks leave 0; scripts pass ranges 0.1/0.5, 0.8/1.9, 1.5/1.5, read as a delay; sorts TASK_PAUSE..FROM_PROGRESS"
}
```
