---
ns: POPULATION
confidence: rage.tools exe-ghidra-consensus-3
---
## _FORCE_POPULATION_REFRESH_AT_COORDS_TASK

```c
// 0x8D383C0A47FA2ECC
Any _FORCE_POPULATION_REFRESH_AT_COORDS_TASK(Vector3 coords, int flags, Any cancellationToken, int typeHandle);
```

## Parameters
* **coords**:
* **flags**:
* **cancellationToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04A816C0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "Wraps the cancellation token and starts async job 145baf100(flags & 3, {1, coords}) whose task handle is returned and awaited by the script; the async twin of 0x8935 (same request, coordinates set). | third blind reading agrees: _FORCE_POPULATION_REFRESH_AT_COORDS_ASYNC"
}
```
